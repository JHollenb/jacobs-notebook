# Work log

## 2026-12-12

- Read the Physics Commons instructions and fetched both public indexes with Python's `urllib.request`. The Founding index contained 1,959 entries and the separate Commons index contained 85 entries. Matched the notebook's December 1 work on Problems 5 and 6 to PC-42 by its source, definition and target AF class. [Instructions](https://openrsi.foundation/openrsi-physics/join.txt) · [Founding index](https://openrsi.foundation/openrsi-physics/data/commons_founding.json)
- Queried the public issue list with `gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search '"PC-42"'` and read issue 156 with `gh issue view 156 --repo OpenRSI-Foundation/physics-commons --comments`. The issue records the accepted resubmission at L4 and score 2. Its first check failed on a missing `submission/Solution.lean`. Both are historical verdicts on Han's submission. [Issue 156](https://github.com/OpenRSI-Foundation/physics-commons/issues/156)
- Ran `git log --reverse --format='%h %as %s' -- quantum/solved/an-e-infinity-lower-bound-for-psc-problem-6.md quantum/solved/rich-vacuum-families-for-psc-problem-5.md` from the notebook root. Commit `c7ad7ad` dated December 1 contains the notebook construction used in the spatial-end proof. Reviewed the registered Lean definitions in the pinned public file. The coordinate chart in the proof satisfies them with exterior radius $1$, cone slope $1/2$, decay exponent $3/4$ and a constant $K=2$. The gated task instruction download returned HTTP 401. The extension is presented as an analytic argument for stronger claims than the two existing checker targets. [Registered definitions](https://raw.githubusercontent.com/youn34756-ship-it/PC-42/7facc36cad10b42a2173d33243d4f1f55fc1d1d7/submission/Solution.lean)
- Read Han's two public extensions. The spatial-end proof here uses the notebook's smooth spacelike truncation, which is a past set and retains an entire flat Cauchy slice. Han's Problem 6 note instead removes timelike half-rays. For maximal developments, adopted Han's null-plane maximality argument and replaced the countable translation coding with a Schottky limit set and marked free-group orbits. The compact set is essential because each boundary point must have an attained null support plane. The convolution chart gives continuous dependence of the metric even at label sequences with marks accumulating on that set. [Problem 5](https://github.com/youn34756-ship-it/PC-42/blob/c5f4869334daae4f5fa32b3b5a6741b531d653f1/extensions/Problem5.md) · [Problem 6](https://github.com/youn34756-ship-it/PC-42/blob/c5f4869334daae4f5fa32b3b5a6741b531d653f1/extensions/Problem6.md)
- Searched the literature for Schottky coding of isometry of flat maximal Cauchy developments. Found the established geometry of flat regular domains and attributed it in the proof. The literature check did not establish priority for the coding result. [Barbot](https://arxiv.org/abs/math/0402257) · [Andersson–Barbot–Béguin–Zeghib](https://arxiv.org/abs/math/0604486)
- Checked the finite Möbius construction with exact rational arithmetic for every reduced word through depth six. At depths one through six the respective counts of disjoint nested intervals were 4, 12, 36, 108, 324 and 972. Every test point landed in its interval and every interval satisfied the contraction bound. The proof establishes the full disk and all-depth statements separately.

## Reproduce the finite arithmetic check

Run this with standard Python 3. It checks the real diameters of the nested disks, all of which have real centres.

```python
from fractions import Fraction as F

radius = F(1, 4)
letters = {'A': (-3, -1), 'a': (-1, -3), 'B': (1, 3), 'b': (3, 1)}
inverse = {'A': 'a', 'a': 'A', 'B': 'b', 'b': 'B'}


def act(letter, point):
    pole, target = letters[letter]
    return F(target) if point is None else target - radius**2 / (point - pole)


def apply_word(word, point):
    for letter in reversed(word):
        point = act(letter, point)
    return point


previous = {'': None}
for depth in range(1, 7):
    current = {}
    for prefix, previous_interval in previous.items():
        for letter in letters:
            if prefix and letter == inverse[prefix[-1]]:
                continue
            word = prefix + letter
            center = F(letters[letter][1])
            lo = apply_word(prefix, center - radius)
            hi = apply_word(prefix, center + radius)
            assert hi > lo and hi - lo <= 2 * radius * F(1, 49)**(depth - 1)
            assert lo < apply_word(word, None) < hi
            if previous_interval is not None:
                prev_lo, prev_hi = previous_interval
                assert prev_lo < lo and hi < prev_hi
            current[word] = (lo, hi)
    intervals = sorted(current.values())
    assert all(left[1] < right[0] for left, right in zip(intervals, intervals[1:]))
    assert len(current) == 4 * 3**(depth - 1)
    print(f'depth {depth}: {len(current)} disjoint nested intervals, all exact checks passed')
    previous = current
```
