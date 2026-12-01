---
title: "2026-10-21 13:30:29 Prime numbers as a spectral phase field"
subtitle: "What a prime helix reveals when its angles become SPF values and its patterns become Fourier queries"
author: "Jake Holl with Codex"
type: blog
category: research
subtype: experiment-report
date: 2026-10-21
created: "2026-10-21T13:30:29-07:00"
timestamp: "2026-10-21T13:30:29-07:00"
status: complete
claim_status: "Exploratory Fourier measurements with matched controls, native SPF32 execution, and exact phase-kernel mechanics. Established number-theory connections are distinguished from measured implementation results and proposed next experiments."
tags: [blog, research, experiment-report, spf, spectral-phase-format, number-theory, prime-numbers, fourier, fft, phase, tensors, mrun]
related:
  - "[[2026-09-30-133152-spf-mathematical-definition]]"
  - "[[2026-10-20-124918-measuring-spectral-organization-as-models-learn]]"
source_code:
  - ../artifacts/prime-spf-2026-10-21/experiment.py
  - ../artifacts/prime-spf-2026-10-21/render.py
  - ../artifacts/prime-spf-2026-10-21/native_boundary_check.py
  - ../../spf-wt-closed-laws/src/spf/tensor/v02.py
  - ../../spf-wt-closed-laws/src/spf/tensor/v02_planes.py
  - ../../spf-wt-closed-laws/src/spf/tensor/v2.py
  - ../../spf-wt-closed-laws/src/spf/tensor/v3.py
source_docs:
  - ../spf/SPF_Algorithm_Reference_v0.2.md
  - ../artifacts/prime-spf-2026-10-21/report.html
source_artifacts:
  - ../artifacts/prime-spf-2026-10-21/results-combined.json
  - ../artifacts/prime-spf-2026-10-21/run-01/results.json
  - ../artifacts/prime-spf-2026-10-21/run-02/results.json
  - ../artifacts/prime-spf-2026-10-21/run-03/results.json
  - ../artifacts/prime-spf-2026-10-21/native-boundary-check.json
  - ../artifacts/prime-spf-2026-10-21/image-provenance.json
jobs: [job-2925bb067e69, job-3790b6d656a8, job-800bdf590025]
---

# 2026-10-21 13:30:29 Prime numbers as a spectral phase field

I saw a visualization of prime numbers winding around a cylinder. The primes formed a corkscrew, with bands and gaps that made the number line look unexpectedly organized. I wanted to know what would happen if we stored those positions in Spectral Phase Format, or SPF, and started computing with them.

The experiment led to a useful connection. The angle of a prime around a cylinder can be read as a Fourier phase. Summing those phases measures how primes occupy arithmetic residue classes. Changing the cylinder’s circumference changes the frequency we are examining. The picture becomes a family of mathematical queries.

We tested several versions of that idea. The strongest harmonics followed known divisibility structure. A spectral band in the ordered prime sequence survived substantial shuffling of the gaps. Existing SPF tensor headers could generate a Fourier kernel compactly, and native SPF transforms recovered approximate counts of prime pairs by their differences and sums.

The emerging picture is a sparse arithmetic source examined through structured phase operators. That gives us a concrete way to connect geometry, number theory, and executable SPF representations.

## Choosing what a sample means

SPF stores a complex value through log magnitude and angular phase. Multiplying represented values adds their phase fields and log magnitudes, subject to the format’s range and numerical rules. The [SPF mathematical definition](../spf/2026-09-30-133152-spf-mathematical-definition.md) describes those operations and their limits.

For the prime experiment, the first choice is what goes along the sample axis. There are several reasonable answers, and they produce different spectra.

| Representation | One sample represents | Frequency is measured in |
|---|---|---|
| Prime locations | An integer, marked 1 if prime and 0 otherwise | Cycles per integer |
| Ordered prime phases | The next prime in the sequence | Cycles per prime index |
| Cylinder tensor | A height and an angular slot | Separate height and angular frequencies |

Start with prime locations. Define a signal that is 1 at each prime and 0 elsewhere. To give it a helix phase, multiply its nonzero entries by

$$
e^{2\pi i n/C},
$$

where $C$ is the number of integers per turn. A sparse tensor can keep the prime addresses, while a phase ramp supplies the angle at each address. Height, or the integer address itself, preserves the information that a wrapped angle would otherwise fold together.

We also tested the literal ordered list of SPF values, using both unit magnitudes and magnitudes proportional to the primes. That experiment asks about the sequence of prime gaps and its growth. It does not ask the same question as transforming a prime indicator on the integer line.

## The harmonics of divisibility

For 6,542 primes below 65,536, consider the normalized phase sum

$$
A(f)=\frac{1}{6542}\sum_{p<65536}e^{-2\pi i fp}.
$$

At frequency $f=1/6$, each prime contributes the phase corresponding to its remainder after division by 6. At $f=1/30$, the phases describe remainders modulo 30. Each frequency is a different way of looking around the cylinder.

The ordinary DFT revealed strong peaks near simple rational frequencies. We also evaluated the rational frequencies directly: a 65,536-point DFT does not land exactly on $1/3$ or $1/5$, so those peaks spread into neighboring bins.

| Frequency | Measured real component of $A(f)$ | Large-bound reference |
|---|---:|---:|
| $1/2$ | −0.999694 | −1 |
| $1/3$ | −0.499771 | −1/2 |
| $1/5$ | −0.253825 | −1/4 |
| $1/6$ | +0.499618 | +1/2 |
| $1/7$ | −0.166548 | −1/6 |
| $1/30$ | −0.124051 | −1/8 |

The sign is part of the geometry. A negative real coefficient has phase near half a turn. A positive coefficient has phase near zero. Keeping the complex coefficient preserves that relationship; displaying only its magnitude hides it.

The sixth-turn example makes the mechanism easy to see. Apart from 2 and 3, primes occupy the remainder classes 1 and 5 modulo 6. Their phases are approximately a sixth of a turn in either direction. The imaginary parts cancel when the classes are equally populated, while the real parts reinforce to give $+1/2$.

Modulo 3, the two available phases lie a third of a turn in either direction. Their average points the other way, giving $-1/2$.

The general large-bound pattern, for fixed reduced rational frequency $a/q$, is

$$
A(a/q)\longrightarrow\frac{\mu(q)}{\phi(q)}.
$$

Here $\phi(q)$ counts the remainder classes coprime to $q$. The Möbius function $\mu(q)$ supplies a sign according to the number of distinct prime factors, and is zero when $q$ contains a squared prime factor. This established relationship connects prime spectra to the circle method in analytic number theory; [Terence Tao’s explanation](https://terrytao.wordpress.com/2012/05/20/heuristic-limitations-of-the-circle-method/) develops the connection.

![Prime harmonics, matched divisibility controls, the height and angle spectrum, and approximate prime-pair recovery](../images/job-2925bb067e69-job-3790b6d656a8-prime-harmonics.png)

*The large spectrum and exact rational-frequency sums use Cartesian references. The two-dimensional spectrum and inverse-transform pair estimates use native packed SPF32 operations. Control error bars show standard deviations across eight seeds.*

We tested that interpretation with random sets that matched the exact prime count inside each 2,048-integer window. One control sampled ordinary integers. Another excluded multiples of 2, 3, and 5, retaining those primes themselves as exceptions. A third also excluded multiples of 7.

At frequency $1/7$, the actual primes had normalized amplitude **0.16655**. The control excluding 2, 3, and 5 averaged **0.01031**. Adding the exclusion for 7 raised it to **0.16580**.

That comparison identifies the main source of this harmonic. It also gives us a practical sequence of experiments: account for known divisibility structure, then examine what remains across different bounds and phase measurements.

## The band in the ordered prime sequence

The literal SPF list was more sensitive to the chosen circumference. We transformed the first 2,048 values of

$$
z_j=e^{2\pi i p_j/C},
$$

where $p_j$ is the prime at index $j$.

With six integers per turn, the spectrum was broadly distributed. Its ten strongest non-DC bins held **3.89%** of the power. Counting-number phases at the same circumference concentrated **96.96%** in their ten strongest non-DC bins.

At 256 integers per turn, the ordered prime phases developed a strong band near **0.0376 cycles per prime index**. The ten strongest non-DC bins now held **58.14%** of the power.

The phase step between consecutive samples is proportional to the prime gap. Larger typical gaps rotate the signal faster. Changes in typical gap size can spread that rotation across a frequency band. A smooth cubic fit to the prime positions produced a nearby band too, suggesting that ordinary growth was contributing substantially.

We then shuffled the gaps. A global shuffle preserved the exact gap histogram and the total extent of the sequence. Shuffling within local windows also preserved each window’s endpoint and its local gap histogram. The resulting positions did not have to be prime.

For 64-gap windows, the ten-bin power fraction ranged from **50.85% to 60.40%** across eight seeds. The actual prime sequence’s 58.14% lay inside that observed range. Much of the band survived the destruction of fine gap ordering.

![Ordered prime phase spectra compared with counting numbers, a smooth trend, and shuffled prime gaps](../images/job-800bdf590025-prime-phase-ordering.png)

*Native SPF transforms show the ordered sequences and shuffled controls. The smooth-trend curve is a Cartesian reference reconstructed from the retained fitted positions. The fit describes the same data; it is not a predictor evaluated on new primes.*

The band remains a real observation. Its dependence on the coordinate system and its survival under shuffling tell us what it can support. Finer correlations in prime ordering need measurements that separate them from these effects.

## A Fourier kernel fits in an SPF tensor header

The Fourier transform itself has a particularly natural SPF representation. Its kernel is

$$
K(k,n)=e^{-2\pi i kn/N}.
$$

The phase is a bilinear polynomial in frequency $k$ and integer address $n$. For suitable power-of-two lengths on SPF32’s 65,536-tick phase ring, its phase codes can be generated exactly through integer arithmetic.

SPF’s existing tensor implementation already has a `mixed_ramp` field for this kind of cross-coordinate term. We used it in `SPFBlockV3` to represent a logical **4,096 × 4,096 Fourier kernel**. We sampled only the kernel entries at the prime addresses needed for ten chosen frequencies, producing 5,640 terms. All generated phase ticks matched the declared kernel. Existing packed reduction recovered those coefficients with **0.091% relative L2 error** against the reference.

A dense table of those kernel words would occupy 64 MiB. Ordinary FFT algorithms also avoid materializing that full table. The useful implementation result here is that SPF’s existing block interface can express the kernel as structure and sample it at requested addresses.

The prime locations remain a separate part of the representation. A sparse `TensorBlock` stores the support, and its header supplies the helix phase. An `SPFBlock` carries the tensor. With 16,384 integer positions and 256 per turn, the helical signal’s native spectrum was exactly the expected 64-bin shift of the unmodulated signal’s native spectrum.

We also arranged the prime mask into a **64 × 256** height-and-angle tensor. Its two-dimensional transform kept those axes distinct. The raw mask required rank 38 to retain 90% of its squared matrix norm, and rank 58 for 99%. The observed prime data therefore did not collapse to a tiny ordinary low-rank matrix in this view, even though the measurement kernel had a compact formula.

## Querying prime differences and sums

Once the prime-location spectrum is available, multiplication changes what we can ask it.

```text
F = FFT(prime_indicator)

IFFT(F × conjugate(F))  → pair counts by difference
IFFT(F × F)            → ordered pair counts by sum
```

The first expression counts prime pairs separated by each distance. The second counts ordered prime pairs adding to each number. Zero padding makes these linear counts rather than counts that wrap around the array.

For prime support below 4,096, native SPF estimated **107.05** pairs at difference 2 against a direct count of **107**. At difference 6, it estimated **208.39** against **208**. At difference 30, it estimated **276.16** against **275**.

These are approximate numerical queries. The exact phase bookkeeping does not make coherent addition and repeated FFT butterflies exact. In particular, rounding an SPF32 result is not a general certificate of an integer count. The pair query also includes all pairs with the requested difference, rather than only consecutive primes.

This is a useful change in perspective: the stored phase field supports several arithmetic measurements through operations already present in SPF.

## Logarithmic phase exposes multiplication

There is another natural coordinate to try. If phase is proportional to the integer itself, adding integers adds their phases. If phase is proportional to the logarithm of the integer, multiplication adds their phases.

For example, define

$$
z_t(n)=n^{-\sigma}e^{-it\log n}.
$$

In ideal arithmetic,

$$
z_t(ab)=z_t(a)z_t(b).
$$

The prime contributions then connect to the Euler product:

$$
\zeta(\sigma+it)=\prod_p\left(1-z_t(p)\right)^{-1},\qquad \sigma>1.
$$

This is an established identity, documented in the [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/25.2#iv). SPF’s log magnitude and phase fields provide a compatible representation for the factors, with finite precision applied to their values.

We checked a bounded Cartesian reference at $\sigma=1.5$, approximating a finite prime product through 12 prime-power terms and comparing it with a finite integer Dirichlet sum across 801 values of $t$. Their relative L2 difference was 0.063%, with different truncations. That panel explored the coordinate change; it did not execute the product natively in SPF.

Linear phase and logarithmic phase expose different relationships. One leads to residue classes and additive pair structure. The other makes the multiplicative structure of integers appear through phase composition.

The next experiment I would want is a residual phase field: preserve the known modular harmonics explicitly, then track the remaining correlations across larger bounds and matched controls. The question becomes whether a relationship survives those changes and can be represented compactly enough for a useful downstream computation.

The corkscrew supplied the first coordinate system. Treating its angles as executable values gives us a way to ask much more precise questions.

## Code and evidence

The [experiment code](../artifacts/prime-spf-2026-10-21/experiment.py), [combined results](../artifacts/prime-spf-2026-10-21/results-combined.json), and [full illustrated report](../artifacts/prime-spf-2026-10-21/report.html) are retained with the post. The [SPF algorithm reference](../spf/SPF_Algorithm_Reference_v0.2.md) defines the word format and numerical operations. The relevant implementation lives in the [tensor header](../../spf-wt-closed-laws/src/spf/tensor/v2.py), [SPFBlockV3](../../spf-wt-closed-laws/src/spf/tensor/v3.py), and [word-plane FFT](../../spf-wt-closed-laws/src/spf/tensor/v02_planes.py).

The scientific panels ran on CPU through mrun. Native FFT counters reported zero Cartesian fallback conversions; a separate [mechanics check](../artifacts/prime-spf-2026-10-21/native-boundary-check.json) blocked Cartesian decode and NumPy FFT entry points while packed FFT, inverse FFT, and reduction executed. The butterflies still perform numerical log and trigonometric work. These measurements establish the stated execution path and approximation errors, without benchmarking a throughput advantage.

The [original report](../artifacts/prime-spf-2026-10-21/run-01/results.json) retains an incorrect tensor-header setup: the producer initially assumed an identity phase-ramp matrix where the default is zero. The [corrected run](../artifacts/prime-spf-2026-10-21/run-02/results.json) supplied the matrix explicitly and repeated only the three affected panels. The [gap-order follow-up](../artifacts/prime-spf-2026-10-21/run-03/results.json) retains all eight seeds per control. The figures use the corrected header results, with their provenance recorded alongside the artifacts.
