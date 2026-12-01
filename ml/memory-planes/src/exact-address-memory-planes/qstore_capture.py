"""Optional frozen Qwen capture using the paper's short-window and full-prefix arms."""

import argparse
import json
import os
from pathlib import Path

import numpy as np
import torch

from qstore import scored, sha256

DOCUMENT_LENGTH = 2048


def documents(tokenizer, corpus, split, count):
    """Read the first qualifying WikiText-103 raw articles in Parquet order."""
    if count == 0:
        return []
    import pyarrow.parquet as parquet

    def article_lines():
        for path in sorted(corpus.glob(f'{split}-*.parquet')):
            yield from parquet.read_table(path, columns=['text'])['text'].to_pylist()

    result, lines = [], []

    def append_article():
        if lines:
            ids = tokenizer(''.join(lines), add_special_tokens=False)['input_ids']
            if len(ids) >= DOCUMENT_LENGTH:
                result.append(np.array(ids[:DOCUMENT_LENGTH], dtype=np.int64))

    for line in article_lines():
        normalized = line.strip()
        if normalized.startswith('= ') and normalized.endswith(' =') and not normalized.startswith('= ='):
            append_article()
            if len(result) == count:
                break
            lines = []
        elif normalized and not normalized.startswith('='):
            lines.append(line)
    else:
        append_article()
    if len(result) != count:
        raise ValueError(f'{corpus}: requested {count} {split} articles, found {len(result)}')
    return result


def plant(tokens, seed):
    """Place four one-token and four two-token keys with an earlier exact follower."""
    tokens = tokens.copy()
    rng = np.random.default_rng(seed)
    present = set(tokens.tolist())
    pool = [int(v) for v in rng.permutation(np.arange(1000, 151643))[:400] if int(v) not in present]
    queries = []
    for i in range(4):
        a, b = pool.pop(), pool.pop()
        source, query = 200 + 100 * i, 1400 + 150 * i
        tokens[source:source + 2] = tokens[query:query + 2] = (a, b)
        queries.append(('pair', query + 1, b, source + 1))
    for i in range(4):
        c, a, b = pool.pop(), pool.pop(), pool.pop()
        source, query = 250 + 100 * i, 1475 + 150 * i
        tokens[source:source + 3] = tokens[query - 1:query + 2] = (c, a, b)
        queries.append(('triple', query + 1, b, source + 2))
    return tokens, queries


def project_targets(hidden, targets, embedding):
    logprobs, top = [], []
    for start in range(0, len(hidden), 128):
        stop = start + 128
        logits = hidden[start:stop].float() @ embedding.T
        logprobs.append(logits.gather(1, targets[start:stop, None])[:, 0] - logits.logsumexp(-1))
        top.append(logits.argmax(-1))
    return torch.cat(logprobs).cpu().numpy(), torch.cat(top).cpu().numpy()


@torch.inference_mode()
def capture_document(model, embedding, tokens, window, stride, device):
    p, starts, _ = scored(window, stride, len(tokens))
    ids = torch.as_tensor(tokens, dtype=torch.long, device=device)
    positions = torch.as_tensor(p, device=device)
    windows = torch.as_tensor(starts[::stride, None] + np.arange(window + stride - 1), device=device)
    hidden = [
        model.model(input_ids=ids[part], use_cache=False).last_hidden_state[:, window - 1:].flatten(0, 1)
        for part in windows.split(30)
    ]
    h_a = torch.cat(hidden)
    h_b = model.model(input_ids=ids[None, :-1], use_cache=False).last_hidden_state[0, positions - 1]
    result = {'x': tokens}
    for arm, h in (('A', h_a), ('B', h_b)):
        result[f'lp{arm}'], result[f'top{arm}'] = project_targets(h, ids[positions], embedding)
        result[f'h{arm}'] = h.cpu().view(torch.int16).numpy().view(np.uint16)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkpoint', type=Path, help='local Qwen checkpoint directory with model.safetensors')
    parser.add_argument('corpus', type=Path, help='local WikiText-103 raw Parquet directory')
    parser.add_argument('output_dir', type=Path)
    parser.add_argument('--window', type=int, choices=(32, 128, 512), default=128)
    parser.add_argument('--test-docs', type=int, default=40)
    parser.add_argument('--val-docs', type=int, default=12)
    parser.add_argument('--planted-docs', type=int, default=8)
    parser.add_argument('--device', default='cuda')
    args = parser.parse_args()
    if args.test_docs < 1 or args.val_docs < 1 or args.planted_docs < 0:
        parser.error('positive test and validation counts and nonnegative planted count required')
    weights = args.checkpoint / 'model.safetensors'
    if not weights.is_file():
        parser.error(f'checkpoint is missing {weights.name}')
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    if any(out.iterdir()):
        parser.error('output directory must be empty')

    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(args.checkpoint, local_files_only=True)
    test = documents(tokenizer, args.corpus, 'test', args.test_docs)
    validation = documents(tokenizer, args.corpus, 'validation', args.val_docs + args.planted_docs)
    planted, queries = [], []
    for i, tokens in enumerate(validation[args.val_docs:]):
        sequence, design = plant(tokens, 109 + i)
        planted.append(sequence)
        queries.append(design)

    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    device = torch.device(args.device)
    model = AutoModelForCausalLM.from_pretrained(
        args.checkpoint, dtype=torch.bfloat16, attn_implementation='sdpa', local_files_only=True,
    ).to(device).eval().requires_grad_(False)
    tied = model.model.embed_tokens.weight
    if model.lm_head.weight.data_ptr() != tied.data_ptr():
        raise ValueError('capture expects a tied language-model head')
    embedding = tied.detach().float()
    stride = args.window // 4
    groups = {'test': test, 'val': validation[:args.val_docs], 'planted': planted}
    for group, sequences in groups.items():
        for i, tokens in enumerate(sequences):
            capture = capture_document(model, embedding, tokens, args.window, stride, device)
            path = out / f'{group}_{i:04d}.npz'
            temp = path.with_suffix('.tmp.npz')
            np.savez(temp, **capture)
            os.replace(temp, path)
    if planted:
        (out / 'planted_queries.json').write_text(json.dumps(queries) + '\n')
    manifest = {
        'W': args.window, 'S': stride, 'document_length': DOCUMENT_LENGTH, 'partial': False,
        'groups': {group: len(sequences) for group, sequences in groups.items()},
        'model_safetensors_sha256': sha256(weights), 'dtype': 'bfloat16',
        'attn': 'sdpa', 'scoring': 'float32 tied unembedding', 'device': str(device),
    }
    (out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')


if __name__ == '__main__':
    main()
