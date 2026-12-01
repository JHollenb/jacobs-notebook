"""Exercise capture, scoring, and replay using a tiny randomly initialized CPU model."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
import torch
from safetensors.torch import save_file
from transformers import Qwen2Config, Qwen2ForCausalLM

from qstore import ngram_snap, prob, sha256
from qstore_capture import capture_document, plant


def main():
    torch.manual_seed(109)
    torch.set_num_threads(1)
    config = Qwen2Config(
        vocab_size=32, hidden_size=16, intermediate_size=32, num_hidden_layers=1,
        num_attention_heads=2, num_key_value_heads=1, tie_word_embeddings=True,
    )
    model = Qwen2ForCausalLM(config).to(dtype=torch.bfloat16).eval().requires_grad_(False)
    embedding = model.model.embed_tokens.weight.detach()
    tokens = np.array([3, 4, 5, 8, 3, 4, 9, 3, 4, 5], dtype=np.int64)
    order, followers, _ = ngram_snap(tokens, tokens, np.array([2, 6, 9]))
    assert order.tolist() == [0, 2, 2]
    assert followers == [None, {5: 1}, {5: 1, 9: 1}]

    # Check the paper's planted design independently of prediction confidence.
    for seed in range(109, 117):
        document, queries = plant(np.arange(2048), seed)
        queries.sort(key=lambda row: row[1])
        orders, counts, _ = ngram_snap(document, document, np.array([row[1] for row in queries]))
        for (kind, position, answer, source), matched_order, count in zip(queries, orders, counts, strict=True):
            assert position - source > 800
            assert matched_order == {'pair': 1, 'triple': 2}[kind]
            assert prob(count, answer) == 1.0

    with TemporaryDirectory(prefix='qstore-smoke-') as scratch:
        root = Path(scratch)
        captures = root / 'captures'
        scored = root / 'scored'
        captures.mkdir()
        weights = root / 'model.safetensors'
        save_file({'model.embed_tokens.weight': embedding}, weights)
        (captures / 'manifest.json').write_text(json.dumps({
            'W': 4, 'S': 1, 'document_length': len(tokens),
            'model_safetensors_sha256': sha256(weights),
        }))
        for group in ('test', 'val', 'planted'):
            for i, document in enumerate((tokens, tokens + 10)):
                record = capture_document(model, embedding.float(), document, 4, 1, torch.device('cpu'))
                np.savez(captures / f'{group}_{i:04}.npz', **record)
        (captures / 'planted_queries.json').write_text(json.dumps([
            [['triple', 9, 5, 2]],
            [['triple', 9, 15, 2]],
        ]))

        scripts = Path(__file__).resolve().parent
        subprocess.run([
            sys.executable, '-B', scripts / 'qstore_score.py', captures, scored,
            '--weights', weights, '--check',
        ], check=True)
        report = root / 'replay.json'
        subprocess.run([sys.executable, '-B', scripts / 'qstore_replay.py', report, scored], check=True)
        result = json.loads(report.read_text())['W4']
        assert result['positions_test'] == 12
        assert result['score_checks']['brute_store_mismatch'] == 0
        assert result['planted']['A+store']['triple']['n'] == 2
        assert result['planted']['store_p_target_at_queries']['triple'] == 0.5

    print('Passed CPU capture, exact store checks, replay, and all 64 planted-lookups checks.')


if __name__ == '__main__':
    main()
