#!/usr/bin/env python3
"""Experiment 1(b) builder: the paper's planted split with ordinary-word keys instead of random-token keys.

Same protocol as `qattach_common.plant` (the builder of the paper's planted split): the same 8 documents (validation
articles 13-20 with >= 2048 Qwen tokens, truncated to 2048), the same per-document seeds (109 + i), 4 one-token ("pair")
and 4 two-token ("triple") keys per document, each written once at a source and repeated at a later query with the
paper's source-to-query distance for that slot (value to value 1200 + 50 i for pairs, 1224 + 50 i for triples), tokens replaced, not inserted.  The value
tokens b are the paper builder's own draws (same seed, same pool, same pop order), so they are identical to the original
planted split and cannot be guessed from context.  What changes:

  key vocabulary   Qwen tokens in [1000, 151643) that decode to a leading space plus >= 2 lowercase ASCII letters
                   (ordinary words), never one of the document's value tokens, never a key already used in the document.
  slot offset      each slot (source and query together, so the distance is unchanged) may move by delta in
                   [-16, 16] tokens from the paper's positions (source 200 + 100 i / 250 + 100 i, query 1400 + 150 i /
                   1475 + 150 i).  At the paper's exact positions the model's next-token distribution is often so peaked
                   that no absent ordinary word lies near the target surprisal (smoke job-1ce2c703c9c0: selection
                   medians 10.8 / 10.6 bits against T = 3.15), so the offset is searched together with the key.
  one-token key a  absent from the document (as in the paper's builder, so the key is once-seen); the (delta, a) whose
                   surprisal under the windowed model A at the query position is closest to T.
  two-token key    (delta, c, a) with c among the 8 most probable eligible words at the first key position (for each
  (c, a)           delta) and a the word (a != c) whose surprisal at the second key position, with c in place, makes
                   s(c) + s(a) closest to T, such that the bigram (c, a) occurs nowhere else in the document.  c and a
                   may occur elsewhere individually (common words do); the store key is the bigram, which is once-seen.
  T                the median key surprisal of matched natural validation positions at W = 128 (from qstore_gate.json),
                   passed on the command line.
Ranking: |surprisal - T|, then |delta|, then token ids.  Surprisal is -log2 softmax(h.float() @ E.float().T) with h the
final post-norm state of frozen Qwen2.5-1.5B (bf16, sdpa, TF32 off) on the exact block window the capture uses for that
position (qattach_common.scored geometry), so it is the value the gate later reads from the receipts, up to batch-shape
numerics.  Slots are filled in query-position order so every query window holds the keys already planted before it.
A candidate is accepted only if, after planting, the exact store at the query target has matched order = key length,
count 1 and the value as its only follower; otherwise the next-ranked candidate is tried.  After all slots, every query
is re-checked on the final document and the value draws are re-checked against `qattach_common.plant` (fail loudly).

usage: python ordinary_plant.py OUT_DIR T_BITS [--n-docs 8] [--W 128] [--max-shift 16]
writes OUT_DIR/ordinary_planted.npz (x planted, base unplanted), planted_queries.json (paper format), selection.json
"""
import argparse
import hashlib
import json
import math
import os
import re
import time

import numpy as np
import torch

import qattach_common as Q

T0 = time.time()
N_VAL = 12                      # planted documents follow the 12 validation documents (qattach_capture.py)
N_C = 8                         # first-word candidates per offset for two-token keys


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


def original_draws(x, seed):
    """the value (and original random key) draws of qattach_common.plant, same order"""
    rng = np.random.default_rng(seed)
    present = set(x.tolist())
    pool = [int(v) for v in rng.permutation(np.arange(1000, 151643))[:400] if int(v) not in present]
    pairs = [(pool.pop(), pool.pop()) for _ in range(4)]
    triples = [(pool.pop(), pool.pop(), pool.pop()) for _ in range(4)]
    return pairs, triples


def store_at(x, p, maxo=8):
    """exact causal doc store at target p: longest k <= maxo with an earlier occurrence of x[p-k:p]; follower counts"""
    for k in range(maxo, 0, -1):
        if p - k < 0:
            continue
        m = np.ones(p - k, bool)                         # i = j - k in [0, p-k-1], j = context end in [k, p-1]
        for r in range(k):
            m &= x[r:r + p - k] == x[p - k + r]
        js = np.flatnonzero(m) + k
        if len(js):
            vals, cnt = np.unique(x[js], return_counts=True)
            return k, dict(zip(vals.tolist(), cnt.tolist()))
    return 0, {}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('out', type=str)
    ap.add_argument('T', type=float)
    ap.add_argument('--n-docs', type=int, default=8)
    ap.add_argument('--W', type=int, default=128)
    ap.add_argument('--max-shift', type=int, default=16)
    args = ap.parse_args()
    W, S, T = args.W, args.W // 4, args.T
    deltas = np.arange(-args.max_shift, args.max_shift + 1)
    os.makedirs(args.out, exist_ok=True)
    from transformers import AutoModelForCausalLM, AutoTokenizer
    import transformers
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    tok = AutoTokenizer.from_pretrained(Q.MODEL)
    model = AutoModelForCausalLM.from_pretrained(Q.MODEL, dtype=torch.bfloat16, attn_implementation='sdpa').cuda().eval()
    for prm in model.parameters():
        prm.requires_grad_(False)
    E = model.model.embed_tokens.weight
    assert model.lm_head.weight.data_ptr() == E.data_ptr(), 'expected tied embeddings'
    Ef = E.float()
    word = re.compile(r'^ [a-z]{2,}$')
    words = np.array([i for i in range(1000, 151643) if word.match(tok.decode([i]))], np.int64)
    log('model loaded; ordinary-word vocabulary', len(words))

    vd = Q.docs_for(tok, 'validation', N_VAL + args.n_docs)
    base = vd[N_VAL:N_VAL + args.n_docs]

    def window(x, v):
        """the capture's block window (input ids) and the row predicting target position v"""
        s = W + ((v - W) // S) * S
        return x[s - W:s + S - 1].copy(), (v - 1) - (s - W)

    @torch.no_grad()
    def surprisal(wins, rows):
        """bits over the word vocabulary for each (window, row); windows all have length W + S - 1"""
        out = []
        for c in range(0, len(wins), 32):
            inp = torch.as_tensor(np.stack(wins[c:c + 32]), device='cuda')
            h = model.model(input_ids=inp).last_hidden_state[torch.arange(inp.shape[0], device='cuda'),
                                                              torch.as_tensor(rows[c:c + 32], device='cuda')]
            z = h.float() @ Ef.t()
            out.append(((torch.logsumexp(z, -1, keepdim=True) - z) / math.log(2))[:, torch.as_tensor(words, device='cuda')].cpu().numpy())
        return np.concatenate(out)                       # (n, len(words))

    planted, queries, sel = [], [], []
    for di, x0 in enumerate(base):
        seed = 109 + di
        pairs, triples = original_draws(x0, seed)
        xp_ref, _ = Q.plant(x0, seed)                    # check: the value draws are exactly the paper builder's
        xr = x0.copy()
        for i, (a, b) in enumerate(pairs):
            s_, qq = 200 + 100 * i, 1400 + 150 * i
            xr[s_], xr[s_ + 1], xr[qq], xr[qq + 1] = a, b, a, b
        for i, (c, a, b) in enumerate(triples):
            s_, qq = 250 + 100 * i, 1475 + 150 * i
            xr[s_:s_ + 3] = (c, a, b)
            xr[qq - 1:qq + 2] = (c, a, b)
        assert np.array_equal(xr, xp_ref), 'value draws differ from qattach_common.plant'
        values = {b for _, b in pairs} | {b for _, _, b in triples}
        slots = sorted([('pair', i, 1400 + 150 * i, 200 + 100 * i) for i in range(4)] +
                       [('triple', i, 1475 + 150 * i, 250 + 100 * i) for i in range(4)], key=lambda t: t[2])
        x = x0.copy()
        used, written = set(), set()
        qdoc, sdoc = [], []
        for kind, i, qq0, s0 in slots:
            excl = np.isin(words, list(values | used))
            if kind == 'pair':
                b = pairs[i][1]
                ws_, rs_ = zip(*[window(x, qq0 + d) for d in deltas])
                sv = surprisal(list(ws_), list(rs_))                     # (n_delta, n_words)
                absent = ~np.isin(words, np.unique(x)) & ~excl
                di_, wi_ = np.nonzero(np.broadcast_to(absent, sv.shape))
                score = np.abs(sv[di_, wi_] - T)
                order = np.lexsort((words[wi_], np.abs(deltas[di_]), score))
                for rank, j in enumerate(order):
                    d, a = int(deltas[di_[j]]), int(words[wi_[j]])
                    qq, s_ = qq0 + d, s0 + d
                    xt = x.copy()
                    xt[s_], xt[s_ + 1], xt[qq], xt[qq + 1] = a, b, a, b
                    k, f = store_at(xt, qq + 1)
                    if k == 1 and f == {b: 1} and int((xt == a).sum()) == 2:
                        break
                else:
                    raise SystemExit(f'doc {di} pair {i}: no candidate key')
                x = xt
                used.add(a)
                written |= {s_, s_ + 1, qq, qq + 1}
                qdoc.append(('pair', qq + 1, b, s_ + 1))
                sdoc.append({'kind': 'pair', 'slot': i, 'shift': d, 'query_p': qq + 1, 'source_p': s_ + 1, 'key': [a],
                             'key_text': [tok.decode([a])], 'value': b, 'value_text': tok.decode([b]),
                             'paper_random_key': [pairs[i][0]], 'selection_bits': [float(sv[di_[j], wi_[j]])],
                             'selection_key_bits': float(sv[di_[j], wi_[j]]), 'rank_tried': rank})
            else:
                b = triples[i][2]
                bigrams = set(zip(x[:-1].tolist(), x[1:].tolist()))
                ws_, rs_ = zip(*[window(x, qq0 + d - 1) for d in deltas])
                sc = surprisal(list(ws_), list(rs_))                     # first key word at qq - 1
                cand = []                                                # (delta index, c word index)
                for k_ in range(len(deltas)):
                    s_c = np.where(excl, np.inf, sc[k_])
                    for wc in np.argsort(s_c, kind='stable')[:N_C]:
                        cand.append((k_, int(wc)))
                wa, ra = [], []
                for k_, wc in cand:
                    qq = qq0 + int(deltas[k_])
                    w_, r_ = window(x, qq)
                    w_[r_] = words[wc]                                   # row r_ holds position qq - 1 and predicts qq
                    wa.append(w_), ra.append(r_)
                sa = surprisal(wa, ra)                                   # second key word at qq, c in place
                cand_k = np.array([k for k, _ in cand])
                cand_w = np.array([w for _, w in cand])
                tot = sc[cand_k, cand_w][:, None] + sa
                ok = np.broadcast_to(~excl, tot.shape).copy()
                for n_, (k_, wc) in enumerate(cand):
                    c = int(words[wc])
                    ok[n_, wc] = False
                    ok[n_, np.isin(words, [a2 for (u, a2) in bigrams if u == c])] = False
                ci, wi = np.nonzero(ok)
                score = np.abs(tot[ci, wi] - T)
                dabs = np.abs(deltas[cand_k[ci]])
                order = np.lexsort((words[wi], words[cand_w[ci]], dabs, score))
                for rank, j in enumerate(order):
                    k_, wc = cand[ci[j]]
                    d, c, a = int(deltas[k_]), int(words[wc]), int(words[wi[j]])
                    qq, s_ = qq0 + d, s0 + d
                    xt = x.copy()
                    xt[s_:s_ + 3] = (c, a, b)
                    xt[qq - 1:qq + 2] = (c, a, b)
                    k, f = store_at(xt, qq + 1)
                    if k == 2 and f == {b: 1}:
                        break
                else:
                    raise SystemExit(f'doc {di} triple {i}: no candidate key')
                x = xt
                used.update((c, a))
                written |= {s_, s_ + 1, s_ + 2, qq - 1, qq, qq + 1}
                qdoc.append(('triple', qq + 1, b, s_ + 2))
                sdoc.append({'kind': 'triple', 'slot': i, 'shift': d, 'query_p': qq + 1, 'source_p': s_ + 2,
                             'key': [c, a], 'key_text': [tok.decode([c]), tok.decode([a])], 'value': b,
                             'value_text': tok.decode([b]), 'paper_random_key': [triples[i][0], triples[i][1]],
                             'selection_bits': [float(sc[k_, wc]), float(sa[ci[j], wi[j]])],
                             'selection_key_bits': float(tot[ci[j], wi[j]]), 'rank_tried': rank})
        # final checks on the finished document
        changed = set(np.flatnonzero(x != x0).tolist())
        assert changed <= written, 'tokens changed outside the planted slots'
        for (kind, p, b, src), d in zip(qdoc, sdoc):
            k, f = store_at(x, p)
            assert k == len(d['key']) and f == {b: 1}, (di, kind, p, k, f)
            assert x[p] == b and x[src] == b and int((x == b).sum()) == 2, (di, kind, p)
            assert p - src == (1200 if kind == 'pair' else 1224) + 50 * d['slot'], (di, kind, 'distance changed')
            if kind == 'pair':
                assert int((x == d['key'][0]).sum()) == 2, (di, 'one-token key not once-seen')
        order = sorted(range(len(qdoc)), key=lambda j: (qdoc[j][0] != 'pair', qdoc[j][1]))   # paper order: pairs, triples
        queries.append([list(qdoc[j]) for j in order])
        sel.append([sdoc[j] for j in order])
        planted.append(x)
        log('doc', di, 'keys', [(d['key_text'], d['shift'], round(d['selection_key_bits'], 2)) for d in sdoc])
    np.savez(os.path.join(args.out, 'ordinary_planted.npz'), x=np.stack(planted), base=np.stack(base))
    json.dump([[[k, int(p), int(b), int(s)] for k, p, b, s in q] for q in queries],
              open(os.path.join(args.out, 'planted_queries.json'), 'w'))
    kb = np.array([d['selection_key_bits'] for doc in sel for d in doc])
    kinds = np.array([d['kind'] for doc in sel for d in doc])
    summary = {k: {'n': int((kinds == k).sum()), 'median': float(np.median(kb[kinds == k])),
                   'min': float(kb[kinds == k].min()), 'max': float(kb[kinds == k].max())} for k in ('pair', 'triple')}
    out = {'T_bits': T, 'W': W, 'S': S, 'n_docs': args.n_docs, 'max_shift': args.max_shift, 'n_first_word': N_C,
           'word_vocab_size': int(len(words)), 'selection_key_bits_summary': summary, 'docs': sel,
           'model': Q.MODEL, 'torch': torch.__version__, 'transformers': transformers.__version__,
           'device': torch.cuda.get_device_name(0), 'dtype': 'bfloat16 weights, fp32 logits, tf32 off', 'attn': 'sdpa',
           'base_docs_sha256': hashlib.sha256(np.stack(base).astype(np.int64).tobytes()).hexdigest(),
           'planted_docs_sha256': hashlib.sha256(np.stack(planted).astype(np.int64).tobytes()).hexdigest(),
           'peak_vram_mb': torch.cuda.max_memory_allocated() / 2**20}
    json.dump(out, open(os.path.join(args.out, 'selection.json'), 'w'), indent=1)
    log('selection key bits', json.dumps(summary))


if __name__ == '__main__':
    main()
