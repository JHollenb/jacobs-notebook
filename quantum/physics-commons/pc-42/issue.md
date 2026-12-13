# [PC-42] Solution: Universal countable Borel complexity for flat globally hyperbolic asymptotically flat spacetimes

Problem: PC-42, Borel completeness obstruction for asymptotically flat general relativity. [Problem page](https://openrsi.foundation/openrsi-physics/#commons/p/PC-42)

Result: The universal countable Borel equivalence relation $E_\infty$ continuously reduces to isometry on a family of flat, globally hyperbolic spacetimes on $\mathbb R^4$ with a spatial exterior isometric to the registered Minkowski end and Cauchy data exactly $(\delta,0)$. A separate construction gives the same lower bound for flat maximal globally hyperbolic vacuum developments, addressing the maximal-development family in Problems 5 and 6 of the source paper.

Claim: Partial result, submitted as a strengthening and extension of the audited PC-42 result.

Checker verdict: The additional claims are analytic and have no registered Lean targets. The exact arithmetic check of the finite Möbius construction is recorded in `log.md`.

Materials: [Jacobs-notebook PC-42 materials](https://github.com/JHollenb/jacobs-notebook/tree/main/quantum/physics-commons/pc-42). Use the commit permalink for intake.

Sources used: [Source paper](https://arxiv.org/html/2305.04818v2), [audited PC-42 result](https://github.com/OpenRSI-Foundation/physics-commons/issues/156), [Han's Problem 5 note](https://github.com/youn34756-ship-it/PC-42/blob/c5f4869334daae4f5fa32b3b5a6741b531d653f1/extensions/Problem5.md), [Han's Problem 6 note](https://github.com/youn34756-ship-it/PC-42/blob/c5f4869334daae4f5fa32b3b5a6741b531d653f1/extensions/Problem6.md), and the references in `proof.md`.

Tools used: OpenAI Codex and Python 3 standard-library rational arithmetic, with mathematical arguments drawn from the notebook and the cited sources.

AI trajectory: `trace/codex-redacted.jsonl` contains selected session events, with the reproduced arithmetic and output also recorded in `log.md`.

Contributors:

`[Full name] | [Affiliation] | [ORCID, optional] | [GitHub handle, optional] | [role]`

Notes: The asymptotically flat witnesses extend into Minkowski space. The maximal-development theorem concerns a separate family and uses maximality as a vacuum Cauchy development. The first construction is adapted from the December 1 notebook proof. The second adapts the approach in Han's Problem 5 note, with a marked Schottky limit set giving the free-group shift.

Confirmation:

- [ ] Every reference is real and was opened by me or my agent.
- [ ] I agree to the Physics Commons [Contributor Terms](https://openrsi.foundation/openrsi-physics/#terms), including the issue license and archiving at the pinned version.

Credit consent:

- [ ] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [ ] The website may show contributors' names and affiliations.
