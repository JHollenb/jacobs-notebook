# A time-shifted receiver bank recovers the BTZ packet missed at A = 0.003

**Date of run:** 2026-11-26 · **Type:** numerical simulation · **Hardware:** CPU-only batch jobs on the GPU host (4 GB RAM, single-threaded BLAS); the detector sweep took about 3 min

## Summary

In a reduced model of a payload crossing a loaded BTZ geometry, a fixed oscillator receiver on the right boundary captures 67.30% of a one-particle packet at opening amplitude $A=10^{-4}$. At the strongest tested amplitude, $A=0.003$, it records only 0.4839%, equal to its vacuum false-receipt rate, even though the loaded geometry still has a receiving branch. We tested whether this miss is a timing miss. The loading delays the packet past the receiver's fixed clock schedule, so the packet would be present but arrive after the bank stops listening. **The prediction, written before the run, was that shifting the bank later by +0.53 clock units restores receipt well above vacuum but below the 63.63% of the stationary-source reference.** The +0.53 value came from a reviewer's estimate of the delay. It was not optimised. The prediction held. With the shifted bank, receipt is 56.54%, the coherent-information lower bound is $+0.1138$ bits per use, and the Bell fidelity conditioned on one particle is 0.99707. Unshifted controls stay at vacuum. The same shifted bank misses the $A=10^{-4}$ packet, which arrives on the original schedule. So the $A=0.003$ miss is a miss of the frozen clock schedule, not a loss of the packet. The caveat is that the shift uses the geometry-derived delay, so the receiver schedule depends on $A$.

## Question

At $A=0.003$ the fixed receiver bank records vacuum-level receipt. Is that because the packet does not arrive, or because it arrives later than the bank's switching window?

## Setup and notation

- **Geometry.** Circular BTZ black hole [1] with two null-dust streams, evolved with Einstein's equations from an outgoing packet with a signed affine profile. The left boundary mass history ramps with amplitude $A$, and the supporting-stress feedback in the transport code scales as $0.1A^2$. The right boundary clock (proper time on the right boundary) is obtained from the loaded radial solution as a *mean boundary-clock map*. Three source variants of that map are used:
  - `zero_opening`: no opening, the vacuum control;
  - `stationary`: a stationary supporting source;
  - `recomputed`: the supporting source recomputed for the loaded geometry, which is the main arm.
- **Receiver.** A chiral derivative field read by a compact current detector, with a one-degree-of-freedom eikonal opening. The receiver is a bank of three oscillators per logical rail at relative timing offsets $(-0.10,0,+0.10)$. Each oscillator has a smooth switching window. Its parameters were chosen once on an earlier pilot and are held fixed: coupling 1.3, half-width 0.15, gap factor 0.9, unchirped, base offset $-0.045$.
- **Bank offset** $\Delta$: an extra clock shift added to the pilot's base offset. $\Delta=0$ is the original receiver.
- **Read-outs**, on the single-particle channel from the dual-rail input to the bank:
  - *receipt*: the maximum probability that the bank registers the particle;
  - *coherent information*: the flagged coherent information for a maximally mixed input, in bits per prepared use. Receiver erasures are included, so this is an achievable-rate lower bound [2];
  - *Bell fidelity*: the Bell fidelity conditioned on one particle being received, where 0.25 means no signal;
  - *vacuum false receipt*: the receipt with no packet, 0.4839%.
- **Grid.** Results are quoted at receiver spacing 0.10 on the finer 2,450-node frequency grid. The 1,440-node grid agrees to within $3\times10^{-4}$ absolute in receipt.

## Method

1. **Arms (a) and (c), reproducing the miss and the control.** The detector was run on the archived mean-clock maps at $A\in\{0.003,10^{-4}\}$ with $\Delta=0$.
2. **Extended map.** The transport was recomputed with the right-clock window extended by $+0.70$, to $s\in[1.3626,2.9726]$. The extension is needed because the shifted bank's switch edge reaches about 2.63 at $\Delta=0.53$ and 2.85 at $\Delta=0.75$, and the switch must stay inside the map nodes. On the old window the new map agrees with the archived one to $1.5\times10^{-9}$. Extending the window alone cannot change receipt, because the original switches lie inside the old window; arm (a′) checks this.
3. **Arm (b) and sweep.** The detector was run on the extended map for $\Delta\in\{0.53,0,0.40,0.60,0.75\}$.

The two scripts gained new command-line flags for this run (`--clock-extra`, `--bank-offset`, `--amplitudes`). Their defaults reproduce the earlier behaviour.

## Results

All numbers are from [`results/arm-ac.json`](results/arm-ac.json) and [`results/shift-*.json`](results/), at 2,450 nodes and spacing 0.10, with the `recomputed` source unless stated. The flat table [`results/summary-all.txt`](results/summary-all.txt) was produced by `src/summarize.py`. Every row is a **simulation** (labelled "measured" in the source notes: a number from the run).

| Arm | $A$ | $\Delta$ | Receipt | Coherent info (bits/use, lower bound) | Bell fidelity | Status |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| (a) original window, reproduce miss | 0.003 | 0 | 0.4839% (= vacuum) | −1.0000 | 0.25000 | simulation |
| (a′) extended map, no shift (control) | 0.003 | 0 | 0.4839% | −1.0000 | 0.25000 | simulation |
| **(b) bank shifted** | 0.003 | **+0.53** | **56.54%** | **+0.1138** | **0.99707** | simulation |
| sweep | 0.003 | +0.40 | 24.87% | −0.5187 | 0.98862 | simulation |
| sweep | 0.003 | +0.60 | 46.81% | −0.0859 | 0.99556 | simulation |
| sweep | 0.003 | +0.75 | 13.49% | −0.7563 | 0.97574 | simulation |
| (c) control, original window | $10^{-4}$ | 0 | 67.30% | +0.3344 | 0.99823 | simulation |
| (c′) control, extended map | $10^{-4}$ | 0 | 67.30% | +0.3344 | 0.99823 | simulation |
| shifted bank on the $10^{-4}$ packet | $10^{-4}$ | +0.53 | 0.4839% (miss) | −1.0000 | 0.25000 | simulation |
| stationary-source reference | 0.003 | 0 | 63.63% | +0.2595 | 0.99791 | simulation |
| stationary source, shifted | 0.003 | +0.53 | 0.4839% (miss) | −1.0000 | 0.25000 | simulation |

The vacuum false-receipt rate is 0.4839% in every arm. With the extended window, the recomputed $A=0.003$ map reaches $z/A=0.2804$, past the 0.24 limit of the old window. That number is in the extended-map file, which is not included here (see Reproduce).

## What it does and doesn't show

- **Shows:** at $A=0.003$ the packet still reaches the right boundary in this model, and a receiver whose schedule is moved later by the geometry-derived delay captures it with positive coherent information. The controls separate timing from capture. An unshifted bank stays at vacuum on the extended map. The same shift on the $A=10^{-4}$ packet misses. The stationary-source arm, whose packet is not delayed, also misses when shifted.
- **The offset was not optimised.** $\Delta=+0.53$ was taken from a reviewer's delay estimate before the run. The coarse sweep puts the peak somewhere in about 0.45–0.58 (0.40 → 24.9%, 0.53 → 56.5%, 0.60 → 46.8%). The true peak may lie slightly above 56.5%. It was not scanned finely.
- **The schedule depends on $A$.** The receiver is told the delay computed from the loaded geometry, so this is not a single fixed receiver that works at every amplitude.
- **Deficit against 63.63%.** The source notes say the deficit is consistent with a roughly 1.5× stretch of the packet. Stretch was not isolated from other causes.
- **Scope.** Only $A\in\{0.003,10^{-4}\}$ were rerun. The model is a reduced chiral eikonal receiver on a mean geometry. Angular channels, joint quantum fluctuations of the supporting stress, and the detector's gravitational backreaction are not included. Single run, no seeds (the computation is deterministic).
- **Custody.** Two early submissions failed or were cancelled because the payload lacked a sibling source directory. This was a deterministic failure, fixed by shipping the whole source tree, and none of the reported numbers come from those jobs.

## Reproduce

The run used the copied scripts in [`src/`](src/), with the same layout as the original research tree. The entry points are [`src/btz-finite-energy-receipt/affine_transport.py`](src/btz-finite-energy-receipt/affine_transport.py) and [`src/btz-finite-energy-receipt/affine_detector.py`](src/btz-finite-energy-receipt/affine_detector.py). They import from the other `src/btz-*` directories. From `src/btz-finite-energy-receipt/`, with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`:

```bash
# extended clock map (<60 s)
python -B affine_transport.py maps-ext.json --clock-map --clock-extra 0.70 --amplitudes 0.003 0.0001
# arms (a), (c) on the archived map (29 s)
python -B affine_detector.py arm-ac.json --mean-clock-map archived-maps.json pilot.json --amplitudes 0.003 0.0001
# arm (b) and sweep (~3 min in total)
for off in 0.53 0.0 0.40 0.60 0.75; do
  python -B affine_detector.py shift-$off.json --mean-clock-map maps-ext.json pilot.json --bank-offset $off --amplitudes 0.003 0.0001
done
python ../summarize.py arm-ac.json shift-*.json
```

Dependencies: Python with NumPy, SciPy and SymPy. **Not reproducible from this directory alone; not re-run.** The scripts also read data files from the original research tree that are not included here: the archived clock maps (1.3 MB), the pilot receiver design `pilot.json`, the prepared in-state `btz-null-in-state/long.json`, and earlier `results.json`/`summary.json` files in the sibling `btz-*` directories. The extended map `maps-ext.json` (2.3 MB) is an intermediate and was dropped for size; it is regenerated by the first command. The final reports are in [`results/`](results/).

## References

1. M. Bañados, C. Teitelboim, J. Zanelli, "The black hole in three-dimensional space-time," Phys. Rev. Lett. 69, 1849 (1992), arXiv:hep-th/9204099.
2. B. Schumacher, M. A. Nielsen, "Quantum data processing and error correction," Phys. Rev. A 54, 2629 (1996), arXiv:quant-ph/9604022.
