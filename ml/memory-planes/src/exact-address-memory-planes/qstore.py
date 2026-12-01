"""Exact, causal document stores and the paper's scoring geometry."""

import hashlib

import numpy as np

K = 16
MAXO = 8
M = 2 + 3 * K


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def scored(window, stride, length=2048):
    """Return target positions and each target's visible prefix start."""
    if not 0 < window < length or not 0 < stride <= length - window:
        raise ValueError("expected a positive window and at least one complete stride")
    blocks = (length - window) // stride
    positions = window + np.arange(blocks * stride)
    starts = positions - window - (positions - window) % stride
    return positions, starts, blocks


def target_split(tokens, positions, starts):
    """Classify each target using only occurrences before that target."""
    first, last = {}, {}
    new = np.zeros(len(positions), dtype=bool)
    inwin = np.zeros_like(new)
    far_any = np.zeros_like(new)
    row = 0
    for index, token in enumerate(tokens.tolist()):
        if index == positions[row]:
            new[row] = token not in last
            inwin[row] = last.get(token, -1) >= starts[row]
            far_any[row] = first.get(token, index) < starts[row]
            row += 1
            if row == len(positions):
                break
        first.setdefault(token, index)
        last[token] = index
    return {
        'new': new, 'inwin': inwin, 'far_only': (~new) & (~inwin), 'far_any': far_any,
    }


def ngram_snap(x, y, ps_pos):
    """Doc suffix-count store of y queried with x's contexts at each p in ps_pos.  Returns (order, follower dicts),
    plus store size (distinct (context, next) entries and distinct contexts, orders 1..8) at the end of the doc."""
    x, y = x.tolist(), y.tolist()
    st, out, ords, want = {}, [], [], set(ps_pos.tolist())
    for t in range(1, int(ps_pos.max()) + 1):
        j = t - 1                                            # insert y[j] after each context ending at j-1
        for k in range(1, MAXO + 1):
            if j - k < 0:
                break
            c = st.setdefault(tuple(y[j - k:j]), {})
            c[y[j]] = c.get(y[j], 0) + 1
        if t in want:
            o, d = 0, None
            for k in range(MAXO, 0, -1):
                if t - k < 0:
                    continue
                c = st.get(tuple(x[t - k:t]))
                if c:
                    o, d = k, dict(c)
                    break
            ords.append(o)
            out.append(d)
    return np.array(ords, np.int8), out, (sum(len(v) for v in st.values()), len(st))


def cache_snap(x, ps_pos):
    x = x.tolist()
    c, out, want = {}, [], set(ps_pos.tolist())
    for t in range(1, int(ps_pos.max()) + 1):
        c[x[t - 1]] = c.get(x[t - 1], 0) + 1
        if t in want:
            out.append(dict(c))
    return out


def topk(d):
    if not d:
        return [], 0.0
    tot = sum(d.values())
    it = sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))
    return [a for a, _ in it[:K]], (it[K][1] / tot if len(it) > K else 0.0)


def prob(d, v):
    return d.get(v, 0) / sum(d.values()) if d else 0.0


def brute_store(x, y, p):
    """Brute force for store r=0/1 at p: longest k <= 8 with j in [k, p-1], y[j-k:j] == x[p-k:p]; counts of y[j]."""
    x, y = x.tolist(), y.tolist()
    for k in range(min(MAXO, p), 0, -1):
        cnt = {}
        for j in range(k, p):
            if y[j - k:j] == x[p - k:p]:
                cnt[y[j]] = cnt.get(y[j], 0) + 1
        if cnt:
            return k, cnt
    return 0, None
