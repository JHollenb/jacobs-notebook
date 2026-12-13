# PC-42 and universal countable Borel complexity

The notebook's construction gives a continuous reduction of the free-group shift $E_\infty$ to isometry of **flat, globally hyperbolic, spatially asymptotically flat spacetimes with exactly Minkowski Cauchy data**. This is a strengthening of PC-42 in its registered spatial-end convention. The witnesses have smooth Lorentzian extensions into Minkowski space. Their Cauchy data have Minkowski space itself as the maximal development. [PC-42](https://openrsi.foundation/openrsi-physics/#commons/p/PC-42)

A second construction puts the same lower bound on isometry of **flat maximal globally hyperbolic vacuum developments**. It encodes the free-group shift in the null support planes of a convex Minkowski domain. These domains belong to the maximal-development family in Problems 5 and 6 of the source paper. [Source paper](https://arxiv.org/html/2305.04818v2)

- [Proof](proof.md)
- [Work log and verification](log.md)
- [Redacted Codex trajectory](trace/codex-redacted.jsonl)
- [Draft Physics Commons issue](issue.md)

Jing-Hong Han's audited solution to PC-42 proves the registered Lean targets. Han's subsequent research notes give an $E_\infty$ construction for spatial asymptotic flatness using timelike slits and a richness construction for flat maximal developments using conical domains. The first result here packages the December 1 notebook construction with its exact spatial end and Cauchy surface. The second extends the conical-domain strategy from a dense translation relation to the universal countable Borel relation. [Audited issue](https://github.com/OpenRSI-Foundation/physics-commons/issues/156) · [Han's Problem 5 note](https://github.com/youn34756-ship-it/PC-42/blob/c5f4869334daae4f5fa32b3b5a6741b531d653f1/extensions/Problem5.md) · [Han's Problem 6 note](https://github.com/youn34756-ship-it/PC-42/blob/c5f4869334daae4f5fa32b3b5a6741b531d653f1/extensions/Problem6.md)

Verification is by reading the analytic proof. The registered Lean interface checks richness of the two original classes. The global-hyperbolicity and maximal-development assertions proved here require review of the additional argument.
