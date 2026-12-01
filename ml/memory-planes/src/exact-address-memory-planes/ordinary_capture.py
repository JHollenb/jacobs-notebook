#!/usr/bin/env python3
"""Experiment 1(b) capture: run the paper's capture (`qattach_capture.py`, unchanged) on the ordinary-key planted
documents written by `ordinary_plant.py`.  The only change is that `qattach_common.plant` is replaced by a lookup that
returns the prepared document and its queries; the lookup first checks that the capture's own document for that seed
is the unplanted base document the builder used.  Everything else (document selection, windows, bf16 sdpa forward,
fp32 tied-unembedding scoring, mid-layer residual capture, manifest) is the capture script's own code.

usage: QATTACH_OUT=DIR python ordinary_capture.py SEL_DIR W n_test n_val n_train n_planted [mid_layer] [budget_s]
(arguments after SEL_DIR are passed to qattach_capture.py; use n_test 0, n_val 12, n_train 0)
"""
import json
import os
import sys

import numpy as np

import qattach_capture as QC
import qattach_common as Q


def main():
    sel_dir = sys.argv[1]
    z = np.load(os.path.join(sel_dir, 'ordinary_planted.npz'))
    planted, base = z['x'], z['base']
    qs = json.load(open(os.path.join(sel_dir, 'planted_queries.json')))
    if int(sys.argv[4]) != 12 or int(sys.argv[3]) != 0 or int(sys.argv[5]) != 0:
        raise SystemExit('expected n_test 0, n_val 12, n_train 0 (planted documents follow the 12 validation documents)')

    def plant(x, seed):
        i = seed - 109
        if not np.array_equal(np.asarray(x, np.int64), base[i]):
            raise SystemExit(f'capture document for seed {seed} is not the builder base document')
        return planted[i].astype(np.int64).copy(), [tuple(q) for q in qs[i]]

    Q.plant = plant
    sys.argv = ['qattach_capture.py'] + sys.argv[2:]
    QC.main()


if __name__ == '__main__':
    main()
