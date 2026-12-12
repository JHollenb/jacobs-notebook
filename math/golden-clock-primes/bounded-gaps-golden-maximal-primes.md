---
title: "Bounded gaps between primes with a maximal golden clock"
type: research-note
status: draft
audit: "independent referee audit 2026-12-01, no fatal issues (checks/AUDIT.md)"
date: 2026-12-01
updated: 2026-12-01
tags: [base-109, golden-map, primes, bounded-gaps, maynard-tao, artin-conjecture, hooley, grh, chebotarev, kummer, twin-primes, parity-barrier, preregistered]
claim_status: "T0(1), T0(2) PROVED by citation (Thorner; Polymath 8b Lemma 3.4), T0(3) CITED (Banks-Freiberg-Turnage-Butterbaugh Cor. 3); T1 PROVED under GRH by adapting Pollack (new parts written out); T2 (inert below, split above) NOT proved, believed open, with a proved first-moment barrier; 25 preregistered numerical checks at 10^6 all pass"
---

# Bounded gaps between primes with a maximal golden clock

**Labels.** PROVED: a complete proof is given here. CITED: taken from the literature, with the exact theorem number; the hypotheses were checked against our setting. ASSERTED: a judgement, a reading of a proof, or a literature claim that was not exhaustively checked. MEASURED: a count compared with a preregistered prediction. CHECKED: an exact computation with zero tolerance.

**Audit.** Independent referee audit 2026-12-01: no fatal issues; the fixes it listed are applied in this version. See [checks/AUDIT.md](checks/AUDIT.md).

## Summary

The user asked for twin primes. Gap 2 is out of reach (parity), and the plan was to prove the realistic substitute in our language: bounded gaps between primes whose golden clock is maximal. This note does that, and it also finds that one part of the plan cannot be done with these methods.

- **T0 (unconditional, PROVED by citation).** For each splitting type (both inert, or both split in \(\mathbb Q(\sqrt5)\)) there are infinitely many prime pairs \(p<q\le p+H\) of that type. Thorner's theorem gives \(H=3000\) directly. Polymath 8b Lemma 3.4 (CITED; it covers each admissible residue class) gives \(H=490\) (both inert) and \(H=482\) (both split) with the tuples listed below.
- **T1 (GRH, PROVED here by adapting Pollack).** There are infinitely many pairs of consecutive primes \(p<q\le p+1836\) that are both inert and both golden-maximal (\(\operatorname{ord}_pC=p+1\), \(\operatorname{ord}_qC=q+1\)). The split analogue holds with \(H=7680\); those primes all have a Fibonacci primitive root. For every \(m\) there are infinitely many runs of \(m\) consecutive primes, all golden-maximal, in intervals of length at most \(H_m=\exp(8m+O(\log m))\). The GRH used is GRH for the Dedekind zeta functions of the Kummer fields \(\mathbb Q(\zeta_n,\varphi^{1/\ell})\).
- **T2 (the twin shape: inert and maximal below, split and maximal above) is NOT proved, at any bounded gap.** The obstacle is not the size of the gap. The two splitting types are a two-colouring of the primes, and a first-moment sieve argument can produce one prime of each colour only if it can produce two specific shifts \(n+h_i\), \(n+h_j\) that are both prime. That is the parity-blocked twin problem at a fixed gap. This is Proposition B below (PROVED for first-moment arguments). Same-colour pairs avoid it because any two of the forms will do. So the method gives bounded \(H\) for "inert and inert" and "split and split", not for "inert then split", and not 2 for anything.
- **Numerics.** 25 preregistered checks on the \(10^6\) table (hashed 2026-12-02T01:23:35Z, committed in `9136c14` before measuring) all pass. The headline: the golden twin certificate (inert–split twins with both clocks maximal) is predicted at 804.0 ± 23.1 below \(10^6\) by the per-prime Kummer model and 810.5 by a Hardy–Littlewood constant \(0.129765\); the count is 835 (not blind: 835 was known).

## 1. The objects, in plain terms

**The golden clock.** \(C=\begin{pmatrix}2&1\\1&1\end{pmatrix}\) is the square of the Fibonacci matrix. Its eigenvalues are \(\varphi^2\) and \(\varphi^{-2}\), with \(\varphi=(1+\sqrt5)/2\) the fundamental unit of \(K=\mathbb Q(\sqrt5)\). Modulo a prime \(p\ne2,5\), the order of \(C\) (the golden clock of \(p\)) equals the order of \(\varphi^2\) in the residue field of \(K\) at \(p\).

**Two kinds of prime.** If \(p\equiv\pm1\pmod5\), then \(p\) splits in \(K\): \(\varphi\) becomes an ordinary number \(r\) modulo \(p\) (a root of \(x^2-x-1\)), and the clock divides \((p-1)/2\). If \(p\equiv\pm2\pmod5\), then \(p\) is inert: the residue field is \(\mathbb F_{p^2}\), the Frobenius sends \(\varphi\) to \(\bar\varphi=-1/\varphi\), so \(\varphi^{p+1}=-1\), and \(\varphi^2\) lives on the "norm-one circle" \(U\subset\mathbb F_{p^2}^\times\) of order \(p+1\). The clock divides \(p+1\). Golden-maximal means the clock is as large as allowed: \((p-1)/2\) or \(p+1\). A maximal clock also certifies primality (proved in the prime-relationships README, §1.2).

**Why maximality is an Artin-type condition.** The clock falls short of maximal exactly when some prime \(\ell\) divides the index of \(\langle\varphi^2\rangle\) in its cyclic group. For each odd \(\ell\) that happens exactly when \(\ell\) divides the group order and \(\varphi\) is an \(\ell\)-th power in the residue field. That in turn is a statement about how \(p\) factors in the Kummer field \(M_\ell=\mathbb Q(\zeta_\ell,\varphi^{1/\ell})\): its Frobenius must be one particular element. So "golden-maximal" is "Frobenius avoids one element in \(M_\ell\), for every \(\ell\)", which is the shape of Artin's primitive root conjecture. Hooley proved Artin's conjecture under GRH by controlling all \(\ell\) at once. Pollack (arXiv:1404.4007) inserted Hooley's argument into the Maynard–Tao sieve and got bounded gaps between primes with a given integer primitive root. T1 is Pollack's argument with the integer \(g\) replaced by the unit \(\varphi\).

**What changes for \(\varphi\), and why it still works.**
- For an integer \(g\), the condition at \(\ell=2\) ("\(g\) is a non-residue") is a congruence condition, and Pollack fixes it with the residue class of \(n\). For \(\varphi\) at split \(p\) the quadratic condition is not a congruence condition: \(\mathbb Q(i,\sqrt\varphi)\) has group \(D_4\). We avoid it instead: at a split \(p\equiv3\pmod4\) the 2-part of the clock is automatically full, so we put every split form in the class \(3\bmod4\).
- At inert \(p\) the 2-part is always full (\(\varphi^{p+1}=-1\)), so no 2-adic condition is needed at all.
- The bad element for inert \(p\) is not the identity but a central involution \(\sigma_0\) of \(\operatorname{Gal}(M_\ell/\mathbb Q)\). It is central, so it is a conjugacy class of size 1, which is exactly what Pollack's counting needs.

**The sieve, in one paragraph.** Maynard–Tao: for a fixed admissible \(k\)-tuple \(h_1<\dots<h_k\), one builds weights \(w(n)\ge0\) on \(n\in[N,2N)\) and shows that the weighted average number of primes among \(n+h_1,\dots,n+h_k\) exceeds \(m-1\); then some \(n\) has \(m\) primes in an interval of length \(h_k-h_1\). The average is \(\theta\sum_iJ^{(i)}/I\to\theta M_k\) with \(\theta<1/4\) (Bombieri–Vinogradov), and Polymath 8b proved \(M_{54}>4.00238\), so \(k=54\) gives two primes. Pollack shows that, under GRH, discarding the primes without the Artin property changes the average by \(o(1)\), once the residue class of \(n\) has been chosen so that small \(\ell\) cannot spoil any form.

## 2. Results

**Theorem T0 (unconditional).** Let \(\tau\in\{\text{inert},\text{split}\}\).
1. There are infinitely many pairs of primes \(p<q\le p+3000\) with \(p\equiv q\equiv2\pmod5\) (both inert; for odd primes this is \(p\equiv q\equiv7\pmod{10}\)), and likewise with \(p\equiv q\equiv4\pmod5\) (both split). CITED: Thorner, arXiv:1401.6677, Theorem 1.1(2), applied to \(K=\mathbb Q(\zeta_5)\) (abelian, conductor 5) and the class of 2, respectively 4. The bound is \(600\cdot5\).
2. There are infinitely many pairs of inert primes \(p<q\le p+490\) and infinitely many pairs of split primes \(p<q\le p+482\). CITED: Polymath 8b, arXiv:1407.4897, Lemma 3.4 with Theorem 3.12(i), Theorem 3.13(i) (\(M_{50,1/25}>4.0043\)) and Bombieri–Vinogradov (their Theorem 2.3), applied in a fixed residue class modulo \(W\) (§4). Lemma 3.4 is stated for each admissible class \(b\bmod W\), and its proof fixes an arbitrary one, so the residue-class reading is literally the cited lemma. The tuples are certified admissible in the required classes (`checks/results/tuple_certificates.json`). With the plain simplex (\(k=54\), Theorem 3.8 and 3.9(vii)) the numbers are 544 and 540.
3. The same holds for \(m\) primes of type \(\tau\) in a bounded interval, for every \(m\). CITED: Banks–Freiberg–Turnage-Butterbaugh, *Consecutive primes in tuples*, arXiv:1311.7003, Corollary 3, which gives \(m\) consecutive primes in the class, within \(\le D\cdot C_m\) (the referee's statement; the constants \(D\), \(C_m\) were not re-derived here). Thorner's Remark 1.9 is not used: it has no proof.

The mixed version (one inert and one split prime at bounded gaps, within \(H\)) is not proved; see T2.

**Theorem T1 (conditional on GRH for \(\zeta_L\), \(L=\mathbb Q(\zeta_n,\varphi^{1/\ell})\), \(\ell\) an odd prime, \(\ell\mid n\)).** Let \(\tau\in\{\text{inert},\text{split}\}\), \(m\ge2\), and let \(\mathcal H\) be a \(\tau\)-golden-admissible \(k\)-tuple (Definition 3.7) with \(M_k>4(m-1)\). Then for infinitely many \(n\), at least \(m\) of the numbers \(n+h\) (\(h\in\mathcal H\)) are golden-maximal primes of type \(\tau\), and they are all the primes in \([n+\min\mathcal H,n+\max\mathcal H]\). In particular:
- **(a)** there are infinitely many pairs of consecutive primes \(p<q\le p+1836\), both inert and golden-maximal (\(\operatorname{ord}_pC=p+1\), \(\operatorname{ord}_qC=q+1\)), both \(\equiv7\) or \(13\pmod{30}\);
- **(b)** there are infinitely many pairs of consecutive primes \(p<q\le p+7680\), both \(\equiv59\pmod{60}\), split and golden-maximal; each of them has a Fibonacci primitive root (an element \(g\) with \(g^2\equiv g+1\) that generates \(\mathbb F_p^\times\));
- **(c)** for every \(m\) there are infinitely many runs of \(m\) consecutive primes, all inert and golden-maximal, in intervals of length \(H_m\le30\,P_{k(m)}^2=\exp(8m+O(\log m))\), where \(k(m)\) is the least \(k\) with \(M_k>4(m-1)\) and \(P_k\) is the \((\pi(2k)+k)\)-th prime.

So, with \(q_1<q_2<\dots\) the golden-maximal primes, \(\liminf(q_{n+1}-q_n)\le1836\) under GRH, and \(\liminf(q_{n+m-1}-q_n)<\infty\) for every \(m\).

**Proposition B (two-colour barrier; PROVED; calling it a "barrier" is ASSERTED).** Split the forms of a tuple into two colours \(A\) and \(B\) (for us: inert classes and split classes), and let \(P_i\) be the weighted probability that form \(i\) is a prime of the required kind. (i) These first moments are consistent with "no \(n\) has a prime of each colour" if and only if \(\max_{i\in A}P_i+\max_{j\in B}P_j\le1\). (ii) If \(P_i+P_j>1\) for some \(i\in A\), \(j\in B\), then \(n+h_i\) and \(n+h_j\) are both prime for some \(n\): a prime pair at the fixed distance \(|h_i-h_j|\). (iii) For the Maynard–Tao and Pollack weights, \(P_i\le\theta<1/4\). Therefore a first-moment sieve argument cannot produce an inert prime and a split prime within any bounded distance unless it can produce a prime pair at a fixed gap, which the parity barrier rules out (CITED as a principle: Selberg; Polymath 8b §8).

**Status of T2.** "\(p\) inert and maximal, \(q\) split and maximal, \(p<q\le p+H\)" is not proved for any \(H\), even under GRH, EH or GEH. What the method gives towards the twin shape is T0 and T1 for each colour separately. To my knowledge the mixed statement is open even without the clock conditions, that is, for "one prime \(\equiv\pm2\) and one \(\equiv\pm1\pmod5\) at bounded gaps" (ASSERTED). The unbounded version is trivial: an inert prime followed by a split prime happens infinitely often, at unbounded gaps. At bounded gaps, Lau (arXiv:2409.12819) proves that some non-constant residue patterns of consecutive primes do occur infinitely often; what is beyond existing methods is proving a *prescribed* one. The AIM workshop "Bounded gaps between primes" (Nov 2014) open-problem list asks for exactly this kind of statement: Pollack asks for primes \(p<q\) with \(q-p\equiv2\pmod4\) at bounded gaps (the mod-4 analogue), Maynard remarks that this is parity-related, and Freiberg asks for \(p_n\equiv a\), \(p_{n+1}\equiv b\)  (ASSERTED: read from a Wayback snapshot by the referee).

**Conjecture G (the golden twin certificate; conjecture, MEASURED at \(10^6\), not blind).** The number of \(p\le x\) such that \(p\) is inert and golden-maximal and \(p+2\) is split and golden-maximal (equivalently \(m=p+1\equiv8\pmod{10}\) with \(\operatorname{ord}_{m-1}C=m\), \(\operatorname{ord}_{m+1}C=m/2\)) is asymptotic to \(C_G\int_2^x dt/\log^2t\), with
\[C_G=\tfrac32\cdot\tfrac13\cdot\tfrac5{16}\prod_{\ell\ge7}\frac{\ell\,\bigl(\ell-3+(1-1/\ell)^2\bigr)}{(\ell-1)^2}=0.129765\ldots,\]
which is the twin-prime constant \(1.320324\) times \(1/3\) (the inert–split share) times the Kummer factor \(0.294847\). Below \(10^6\): 835 counted, 810.5 predicted (ratio 1.030).

## 3. Algebraic lemmas (new here; all PROVED)

Throughout, \(p\nmid10\), \(\mathfrak p\mid p\) in \(\mathcal O_K\), \(\ell\) is an odd prime, \(\beta=\varphi^{1/\ell}\in\mathbb R\), and \(M_\ell=\mathbb Q(\zeta_\ell,\beta)\).

**Lemma 3.1 (the clock is the order of \(\varphi^2\)).** \(C=F^2\) with \(F=\begin{pmatrix}1&1\\1&0\end{pmatrix}\), whose characteristic polynomial \(x^2-x-1\) has roots \(\varphi,\bar\varphi\) modulo \(\mathfrak p\). The eigenvalues \(\varphi^2\), \(\bar\varphi^2=\varphi^{-2}\) of \(C\) differ by \((\varphi-\bar\varphi)(\varphi+\bar\varphi)=\sqrt5\ne0\bmod\mathfrak p\), so \(C\) is diagonalizable over \(\mathcal O_K/\mathfrak p\) and \(\operatorname{ord}_pC=\operatorname{ord}(\varphi^2\bmod\mathfrak p)\). ∎

**Lemma 3.2 (inert criterion).** Let \(p\) be inert, \(U\subset\mathbb F_{p^2}^\times\) the subgroup of order \(p+1\). Then \(\varphi^{p+1}=-1\), \(\varphi^2\in U\), \(v_2(\operatorname{ord}\varphi^2)=v_2(p+1)\), and \(p\) is golden-maximal iff no odd prime \(\ell\) divides \([U:\langle\varphi^2\rangle]\). For odd \(\ell\mid p+1\): \(\ell\mid[U:\langle\varphi^2\rangle]\iff\varphi\in(\mathbb F_{p^2}^\times)^\ell\).

*Proof.* Frobenius is the conjugation of \(K\), so \(\varphi^p=\bar\varphi=-\varphi^{-1}\). Hence \(\operatorname{ord}\varphi\) divides \(2(p+1)\) but not \(p+1\), which gives the 2-adic statement, and \(\operatorname{ord}\varphi^2=p+1\) iff no odd \(\ell\) divides the index. For the last claim put \(y=\varphi^{(p+1)/\ell}\), so \(y^\ell=-1\). Then \(\ell\mid[U:\langle\varphi^2\rangle]\iff y^2=1\), and \(\varphi\in(\mathbb F_{p^2}^\times)^\ell\iff\varphi^{(p^2-1)/\ell}=y^{p-1}=1\). If \(y^2=1\) then \(y^{p-1}=1\). Conversely \(y^{p-1}=1=y^{2\ell}\) gives \(y^{\gcd(p-1,2\ell)}=y^2=1\), because \(\ell\nmid p-1\). ∎

**Lemma 3.3 (split criterion).** Let \(p\) split, \(r=\varphi\bmod\mathfrak p\in\mathbb F_p^\times\), \(I=[\mathbb F_p^\times:\langle r\rangle]\). Then \(p\) is golden-maximal iff \(I=1\), or \(I=2\) and \(p\equiv3\pmod4\). Equivalently: no odd \(\ell\) divides \(I\), and (\(p\equiv3\pmod4\) or \(r\) is a non-square). For odd \(\ell\): \(\ell\mid I\iff p\equiv1\pmod\ell\) and \(r\in(\mathbb F_p^\times)^\ell\).

*Proof.* \(\operatorname{ord}r^2=\operatorname{ord}r/\gcd(2,\operatorname{ord}r)\), so \([\mathbb F_p^\times:\langle r^2\rangle]=I\cdot\gcd(2,(p-1)/I)\), and this equals 2 iff \(I=1\), or \(I=2\) with \((p-1)/2\) odd. If \(p\equiv1\pmod4\) then \(I=2\) is excluded and \(2\mid I\iff r\) is a square. The \(\ell\)-statement is the definition of the index in a cyclic group. The criterion does not depend on the choice of \(\mathfrak p\): \(\bar r=-1/r\), \(-1\) is an \(\ell\)-th power for odd \(\ell\), and for \(p\equiv1\pmod4\) it is a square. ∎

**Lemma 3.4 (the Kummer fields).**
1. \(M_\ell\) is Galois over \(\mathbb Q\), contains \(K\), and \([M_\ell:\mathbb Q]=2\ell(\ell-1)\) for \(\ell\ne5\) (20 for \(\ell=5\)).
2. If \(\ell\nmid f\) and \(5\mid f\), then \(\mathbb Q(\zeta_f)\cap M_\ell=K\) and \(L=\mathbb Q(\zeta_f)M_\ell=\mathbb Q(\zeta_{f\ell},\beta)\) has degree \(\ell(\ell-1)\varphi(f)\).
3. For \(\ell\ne5\), \(\operatorname{Gal}(M_\ell/\mathbb Q)\) consists of the maps \(\zeta_\ell\mapsto\zeta_\ell^a\), \(\sqrt5\mapsto s\sqrt5\), \(\beta\mapsto\zeta_\ell^b\beta\) (\(s=1\)) or \(\beta\mapsto-\zeta_\ell^b\beta^{-1}\) (\(s=-1\)), for \(a\in(\mathbb Z/\ell)^\times\), \(s=\pm1\), \(b\in\mathbb Z/\ell\). The element \(\sigma_0=(a,s,b)=(-1,-1,0)\) is central.
4. The primes ramified in \(L\) divide \(5f\ell\).

*Proof.* (1) The roots of \(x^{2\ell}-x^\ell-1=(x^\ell-\varphi)(x^\ell-\bar\varphi)\) are \(\zeta^j\beta\) and \(-\zeta^j\beta^{-1}\), all in \(M_\ell\), and \(\sqrt5=2\beta^\ell-1\in M_\ell\). The units of \(K\) are \(\pm\varphi^n\), so \(\varphi\notin K^{\times\ell}\) and \(x^\ell-\varphi\) is irreducible over \(K\) (Capelli). If \(\beta\) lay in an abelian extension \(E\supseteq K\) of \(\mathbb Q\), then \(K(\beta)\subseteq E\) would be Galois over \(K\), so it would contain every root \(\zeta^j\beta\), hence \(\zeta_\ell\in K(\beta)=\mathbb Q(\beta)\subset\mathbb R\), which is false. With \(E=K(\zeta_\ell)\), Kummer theory gives \([M_\ell:K(\zeta_\ell)]=\ell\). The only quadratic subfield of \(\mathbb Q(\zeta_\ell)\) is \(\mathbb Q(\sqrt{\pm\ell})\), so \([K(\zeta_\ell):\mathbb Q]=2(\ell-1)\) for \(\ell\ne5\). (2) The same argument with \(E=\mathbb Q(\zeta_{f\ell})\supseteq K\) gives \([L:\mathbb Q]=\ell\,\varphi(f\ell)\). Then \([\mathbb Q(\zeta_f)\cap M_\ell:\mathbb Q]=\varphi(f)[M_\ell:\mathbb Q]/[L:\mathbb Q]=2\), and the intersection contains \(K\). (3) An automorphism is determined by \((a,s,b)\), the images listed are the only possible ones, and there are \(2\ell(\ell-1)\) of them. For \(\tau=(a',s',b')\) one computes \(\tau\sigma_0(\beta)=\sigma_0\tau(\beta)=-\zeta^{-b'}\epsilon_{s'}\beta^{-s'}\) with \(\epsilon_{\pm1}=\pm1\), and on \(\zeta_\ell\), \(\sqrt5\) the two act through abelian quotients. (4) \(\varphi\) is a unit, so \(K(\zeta_{f\ell},\beta)/K(\zeta_{f\ell})\) ramifies only above \(\ell\). ∎

**Lemma 3.5 (Frobenius form of the bad events).** Let \(p\nmid10\ell\).
- *Inert:* \(\ell\mid[U:\langle\varphi^2\rangle]\iff\operatorname{Frob}_p=\sigma_0\) in \(\operatorname{Gal}(M_\ell/\mathbb Q)\). Never for \(\ell=5\).
- *Split:* \(\ell\mid[\mathbb F_p^\times:\langle r\rangle]\iff\operatorname{Frob}_p=1\), i.e. \(p\) splits completely in \(M_\ell\).

*Proof.* The \(2\ell\) conjugates \(\zeta^j\beta\), \(-\zeta^j\beta^{-1}\) stay distinct modulo any \(\mathfrak P\mid p\): their differences are units times \(\zeta^i-\zeta^j\) or \(\zeta^j\beta^2+\zeta^i\), and the latter vanishing would force \(\varphi^4\equiv1\), i.e. \(p\mid N(\varphi^4-1)=-5\). So \(\operatorname{Frob}_{\mathfrak P}(\beta)\) is the conjugate congruent to \(\beta^p\), and \(\operatorname{Frob}_{\mathfrak P}^2\) fixes \(\beta\) iff \(\beta\bmod\mathfrak P\in\mathbb F_{p^2}\). Inert: \(\operatorname{Frob}_p=(p\bmod\ell,-1,b)\) for some \(b\). One computes \((a,-1,b)^2(\beta)=\zeta^{(a-1)b}\beta\), so among \(a=-1\) only \(b=0\) has order 2. If \(p\equiv-1\pmod\ell\) and \(\varphi\in\mathbb F_{p^2}^{\times\ell}\), then \(x^\ell-\varphi\) splits over \(\mathbb F_{p^2}\ni\zeta_\ell\), so \(\beta\bmod\mathfrak P\in\mathbb F_{p^2}\); since also \(p^2\equiv1\pmod\ell\), \(\operatorname{Frob}_p^2=1\) and \(\operatorname{Frob}_p=\sigma_0\). Conversely \(\operatorname{Frob}_p=\sigma_0\) gives \(p\equiv-1\pmod\ell\) and residue degree 2, so \(\beta\bmod\mathfrak P\in\mathbb F_{p^2}\). Apply Lemma 3.2. For \(\ell=5\): \(p\equiv\pm2\pmod5\) gives \(5\nmid p+1\). Split: Dedekind–Kummer for \(x^\ell-\varphi\) over \(K(\zeta_\ell)\). ∎

The bad set at \(\ell\) therefore has Chebotarev density \(1/(2\ell(\ell-1))\) for inert primes and for split primes (\(\ell\ne5\)); split at \(\ell=5\) it is \(1/20\). Linear disjointness over \(K\) of the fields \(M_\ell\), \(\ell\ge3\), \(\ell\ne5\), together with \(\mathbb Q(\zeta_4)\) (used only in this density check, not in the proof of T1) follows from the same \(\mathbb Q(\zeta_n,\varphi^{1/n})\) degree argument as Lemma 3.4(1),(2) (the Kummer-theory degree \(n\varphi(n)\) for the compositum, up to the factor 2 from \(K\)). Also, a prime \(p\) is split-maximal iff a Fibonacci primitive root exists, since a primitive root \(g\) with \(g^2=g+1\) is a root \(r\) or \(-1/r\) of \(x^2-x-1\) generating \(\mathbb F_p^\times\). With this, the Chebotarev densities reproduce the known densities: inert half \(\prod_{\ell\ge3,\ell\ne5}(1-\frac1{\ell(\ell-1)})=0.787275\), and split half \(\frac34\cdot\frac9{10}\cdot0.787275=0.531411\), i.e. \(27A/38\) of all primes have a Fibonacci primitive root (Lenstra 1977, Theorem 8.1, under GRH, CITED via Moree's survey arXiv:math/0412262; the inert half is the quadratic-field variant there, "known only under GRH").

**Lemma 3.6 (Hooley step).** If \(\operatorname{ord}_pC=t\), then \(p\mid L_{2t}-2\), where \(L\) are the Lucas numbers. The integer \(L_{2t}-2\) is positive and has at most \(2t\) prime factors. *Proof.* \(C^t\equiv I\) gives \(\varphi^{2t}\equiv1\bmod\mathfrak p\), so \(p\mid N_{K/\mathbb Q}(\varphi^{2t}-1)=2-L_{2t}\). Also \(3\le L_{2t}<4^t\). ∎

**Definition 3.7 (golden-admissible tuples).** Let \(\varepsilon_{\rm I}=-1\) and \(\varepsilon_{\rm S}=+1\). A set \(\mathcal H\) of \(k\) integers of one parity is \(\tau\)-golden-admissible if there is an integer \(c\) such that every \(r=c+h\) satisfies
- \(\tau=\)I: \(r\) odd, \(r\equiv1\pmod3\), \(r\equiv2\) or \(3\pmod5\), that is, \(r\equiv7,13\pmod{30}\);
- \(\tau=\)S: \(r\equiv3\pmod4\), \(r\equiv2\pmod3\), \(r\equiv4\pmod5\), that is, \(r\equiv59\pmod{60}\);

and for every prime \(\ell\ge7\) the set \(\mathcal H\bmod\ell\) misses two adjacent residues. The last condition is automatic for \(\ell>2k\).

**Lemma 3.8 (golden presieve).** If \(\mathcal H\) is \(\tau\)-golden-admissible and \(D\ge7\), then there is \(\nu\) modulo \(W_D=4\prod_{3\le\ell\le D}\ell\) such that for every \(h\in\mathcal H\), \(\nu+h\) lies in the classes of Definition 3.7 and \(\nu+h\not\equiv0,\varepsilon_\tau\pmod\ell\) for \(7\le\ell\le D\). For any prime \(p=n+h>5\) with \(n\equiv\nu\pmod{W_D}\): \(p\) has type \(\tau\), no prime \(\ell\le D\) divides \(p-\varepsilon_\tau\) except \(\ell=2\), and for \(\tau=\)S also \(p\equiv3\pmod4\). Hence by Lemmas 3.2, 3.3 and 3.5: \(p\) is golden-maximal unless \(\operatorname{Frob}_p\in M_\ell\) equals \(\sigma_\tau\) (\(\sigma_{\rm I}=\sigma_0\), \(\sigma_{\rm S}=1\)) for some prime \(\ell>D\) with \(\ell\mid p-\varepsilon_\tau\). *Proof.* By the Chinese remainder theorem. At \(\ell\ge7\), if \(\mathcal H\) misses the adjacent residues \(u,u+1\), take \(\nu\equiv-u-1\) (I) or \(-u\) (S). At 3 and 5, \(\varepsilon_\tau\) is excluded by the classes: for I, \(p\equiv1\pmod3\) and \(5\nmid p+1\); for S, \(p\equiv2\pmod3\) and \(p\equiv4\pmod5\). ∎

**Lemma 3.9 (golden-admissible tuples of every size).** \(\{30p^2:p\text{ prime},\ 2k<p\le P_k\}\) (\(k\) elements, \(c=7\)) is I-golden-admissible, and \(\{60p^2\}\) (\(c=59\)) is S-golden-admissible. *Proof.* For \(7\le\ell\le2k\), \(p^2\) runs through non-zero squares, so \(\mathcal H\bmod\ell\) has at most \((\ell-1)/2\) residues. The at least \((\ell+1)/2\) missing residues include two adjacent ones. For \(\ell>2k\) at most \(k<\ell/2\) residues are present. ∎ For \(k=54\) this gives diameter 4,960,800; the search below does far better.

## 4. Proof of T0

(1) is Thorner's Theorem 1.1(2) verbatim. Its hypotheses: \(\mathbb Q(\zeta_5)/\mathbb Q\) is Galois and abelian, \(q=5\) is the least conductor, and \(\mathcal P=\{p:\operatorname{Frob}_p=\sigma_2\}=\{p\equiv2\pmod5\}\).

(2) Polymath 8b Lemma 3.4 says: if for every admissible \(k\)-tuple and every class \(b\pmod W\) with all \(b+h_i\) coprime to \(W\) one can find weights with the bounds (3.1)–(3.3), then DHL\([k,m+1]\) holds. The proof (§3, after Lemma 3.4) picks one such \(b\) and finds \(n\equiv b\pmod W\) in \([x,2x]\) with \(m+1\) primes among \(n+h_i\). Theorems 3.8 and 3.12 construct the weights for every such \(b\). So the conclusion holds for any prescribed admissible \(b\), here one with all \(b+h_i\) in the inert (respectively split) classes mod 30, which exists for the certified tuples. With Theorem 3.12(i) (EH\([\vartheta]\) for every \(\vartheta<1/2\) by Bombieri–Vinogradov, \(\varepsilon=1/25\), \(1+\varepsilon<1/\vartheta\)) and \(M_{50,1/25}>4.0043>2/\vartheta\), we get two primes among the 50 forms, both of type \(\tau\). The diameters are 490 (I) and 482 (S). The residue-class reading is CITED, not asserted: it is literally Polymath 8b Lemma 3.4, whose hypothesis covers each admissible class \(b\bmod W\) and whose proof fixes an arbitrary one. It is the same freedom Pollack (§3.2) and Thorner (§3) use. ∎

## 5. Proof of T1 (Pollack's argument with \(g\) replaced by \(\varphi\))

**Set-up.** This follows Pollack, arXiv:1404.4007, §3. Fix \(\tau\), a \(\tau\)-golden-admissible \(k\)-tuple \(\mathcal H\), and \(\theta<1/4\). Let \(D_0=\log\log\log N\), \(W=W_{D_0}\) (Lemma 3.8), and \(\nu\) as in Lemma 3.8. Pollack's \(W=\operatorname{lcm}[g_0,\prod_{p\le D_0}p]\) already contains a power of 2 when \(g_0\) is even, and his Proposition 3.1 (Maynard's Proposition 4.1) is applied with it. Take the weights \(w(n)\) of Pollack's Proposition 3.1 with \(R=N^\theta\). Let \(\tilde{\mathcal P}_\tau\) be the golden-maximal primes of type \(\tau\), and
\[\tilde S_2^{(m)}=\sum_{N\le n<2N,\ n\equiv\nu(W)}\chi_{\tilde{\mathcal P}_\tau}(n+h_m)\,w(n).\]
It suffices (Pollack (3.5)) to show \(S_2^{(m)}-\tilde S_2^{(m)}=o\bigl(\varphi(W)^kW^{-k-1}N(\log N)^k\bigr)\).

**Reduction (Pollack (3.7)).** For \(\ell>D_0\) let \(\mathcal P_\ell\) be the set of primes \(p\equiv\varepsilon_\tau\pmod\ell\) with \(\operatorname{Frob}_p=\sigma_\tau\) in \(M_\ell\). By Lemma 3.8, for \(n\equiv\nu\) and \(p=n+h_m\) prime, \(0\le\chi_{\mathcal P}(p)-\chi_{\tilde{\mathcal P}_\tau}(p)\le\sum_{\ell>D_0}\chi_{\mathcal P_\ell}(p)\). The primes \(\ell\le D_0\) contribute nothing, which is Pollack's use of his Lemma 3.3(ii),(iii). For us the analogue of his (iii), the quadratic condition, is vacuous: inert primes need none, and split forms are \(\equiv3\pmod4\). Split the sum over \(\ell\) into Pollack's four ranges.

**Range 1, \(D_0<\ell\le(\log N)^{100k}\).** Expanding \(w\), the inner sum counts primes \(p\in[N+h_m,2N+h_m)\) in one class \(a\pmod f\), \(f=W\prod_i[d_i,e_i]\), with \(\operatorname{Frob}_p=\sigma_\tau\) in \(M_\ell\). We need \(\ell\nmid f\). First, \(\ell>D_0\) gives \(\ell\nmid W\). Second, if \(\ell\mid d_i\), then \(\ell\mid n+h_i\) and \(\ell\mid n+h_m-\varepsilon_\tau\), so \(\ell\mid h_m-h_i-\varepsilon_\tau\). That number is odd, hence non-zero, and smaller than \(D_0\) in absolute value for large \(N\), so this is impossible. (Pollack: \(q\nmid h_m-h_i-1\).) By Lemma 3.4(2), \(L=\mathbb Q(\zeta_f)M_\ell\) has degree \(\ell(\ell-1)\varphi(f)\), and the two conditions pick out a single element of \(\operatorname{Gal}(L/\mathbb Q)\), which is a fibre product of \((\mathbb Z/f)^\times\) and \(\operatorname{Gal}(M_\ell/\mathbb Q)\) over \(\operatorname{Gal}(K/\mathbb Q)\). The two conditions are compatible on \(K\) because \(a\) lies in a class of type \(\tau\). That element is central because \(\sigma_\tau\) is (Lemma 3.4(3)). By Lemma 3.4(4) and Pollack's Lemma 2.4 (Serre), \(\log|\Delta_L|\ll[L:\mathbb Q]\log N\). Pollack's Theorem 2.3 (Lagarias–Odlyzko–Serre, GRH for \(\zeta_L\)) then gives the count
\[\frac{1}{\ell(\ell-1)\varphi(f)}\int_{N+h_m}^{2N+h_m}\frac{dt}{\log t}+O(N^{1/2}\log N),\]
which is Pollack's (3.14) with \(q\) replaced by \(\ell\). From here his main-term analysis ((3.15), (3.16) and the \(y^{(m)}\) variables after them) is unchanged and gives \(\ll F_{\max}^2\varphi(W)^kW^{-k-1}N(\log N)^k\sum_{\ell>D_0}\frac1{\ell(\ell-1)}=o(\cdot)\). The error is \(\ll N^{1/2}R^2(\log N)^{104k+1}=o(N)\).

**Range 2, \((\log N)^{100k}<\ell\le N^{1/2}(\log N)^{-100k}\).** Cauchy–Schwarz with Pollack's Lemma 3.5, which does not involve \(g\). Following Pollack, first make the bad-prime sets \(\mathcal P_\ell\) disjoint (it costs at most a \(\log N\) factor). This needs \(\#\{p\le3N:p\in\bigcup\mathcal P_\ell\}\). Theorem 2.3 in \(M_\ell\), with a class of size 1 in a group of order \(2\ell(\ell-1)\) and ramification only at \(5\ell\), gives \(\frac{\operatorname{Li}(3N)}{2\ell(\ell-1)}+O(N^{1/2}\log N)\) per \(\ell\). Summed over the range this is \(O(N(\log N)^{-100k})\), as in Pollack.

**Range 3, \(N^{1/2}(\log N)^{-100k}<\ell\le N^{1/2}(\log N)^{100k}\).** Use \(\chi_{\mathcal P_\ell}(x)\le\mathbf 1[x\equiv\varepsilon_\tau\bmod\ell]\). Pollack's computation for \(\mathcal A_q=\{n\equiv1\bmod q\}\) applies verbatim to \(\{n\equiv\varepsilon_\tau\bmod\ell\}\). It uses only \(\ell>R\ge d_i,e_i\), and \(\sum_{\ell\in\text{range}}1/\ell\ll\log\log N/\log N\).

**Range 4, \(\ell>N^{1/2}(\log N)^{100k}\).** If \(p\in\mathcal P_\ell\), then \(\ell\) divides the index of \(\langle\varphi^2\rangle\) in \(U\) (order \(p+1\)) or of \(\langle r\rangle\) in \(\mathbb F_p^\times\). Either way \(t=\operatorname{ord}_pC\le(p+1)/\ell<3N^{1/2}(\log N)^{-100k}\). By Lemma 3.6, \(p\mid L_{2t}-2\), so the number of such \(p\) is \(\ll\sum_{t\le T}t\ll N(\log N)^{-200k}\). Conclude by Cauchy–Schwarz as in range 2. This replaces Pollack's "\(g^\ell-1\) has \(O(\ell)\) prime factors".

**Conclusion.** \(\tilde S_2/S_1\to\theta\sum_iJ_k^{(i)}(F)/I_k(F)\). Polymath 8b Theorem 3.9(vii) gives a polynomial \(F\) on the simplex with ratio \(>4.00238\). With \(\theta\) close to \(1/4\), \(\tilde S_2>S_1\), so some \(n\) has two forms that are golden-maximal primes of type \(\tau\). For \(m\) forms one needs \(M_k>4(m-1)\): \(k=41588\) suffices for \(m=3\) (Theorem 3.9(ix), \(M_{41588}>8\)), and \(M_k\ge\log k-C\) (Theorem 3.9(xi)) gives \(k(m)=e^{4m+O(1)}\). Lemma 3.9 then gives \(H_m\le30P_{k(m)}^2\ll k^2\log^2k=\exp(8m+O(\log m))\).

**Consecutive version (Pollack, Theorem 4.1).** Add to \(\nu\) the conditions \(\nu\equiv-h\pmod{p^{(h)}}\) for distinct primes \(p^{(h)}\in[D_0/2,D_0)\), one for each \(h\in[h_1,h_k]\setminus\mathcal H\) of the parity of \(\mathcal H\). This is consistent with Lemma 3.8. We need \(\nu+h_i\not\equiv0,\varepsilon_\tau\), that is \(h_i-h\not\equiv0\) and \(h_i-h\not\equiv\varepsilon_\tau\pmod{p^{(h)}}\), and both hold because \(0<|h_i-h|<p^{(h)}\), \(|h_i-h-\varepsilon_\tau|<p^{(h)}\), and \(h_i-h\) is even while \(\varepsilon_\tau\) is odd. Every \(n+h\) with \(h\notin\mathcal H\) is then composite. With \(X\) the number of prime forms and \(Y\) the number of prime forms that are not maximal, \(\Pr(X\ge m)\ge(\mathbb E X-(m-1))/k\gg1\) and \(\Pr(Y>0)\le\mathbb E Y=o(1)\). So some \(n\) has at least \(m\) primes in \([n+h_1,n+h_k]\), all of them golden-maximal. ∎

**Which GRH.** Ranges 1 and 2 use GRH for \(\zeta_L\) with \(L=\mathbb Q(\zeta_{f\ell},\varphi^{1/\ell})\) and \(L=M_\ell=\mathbb Q(\zeta_\ell,\varphi^{1/\ell})\). Nothing else is conditional. Bombieri–Vinogradov is unconditional. The verification of Alpöge's November release covers Dirichlet $L$-functions. T1 retains the stated Dedekind-zeta hypotheses. [Scope of the formal verification](https://math.mit.edu/~drew/grh/) · [Finite zeta estimates in the Riemann mirror note](../riemann-mirror.md)

## 6. The twin shape (T2): what the method gives, and why not more

**What it gives towards "inert maximal \(p\), split maximal \(p+2\)".** It gives T1(a) (inert maximal pairs within 1836) and T1(b) (split maximal pairs within 7680), each infinitely often under GRH, and T0 for the types alone. It does not give a mixed pair at any distance.

**Proof of Proposition B.** (i) If a distribution on \(\{0,1\}^{\mathcal H}\) is supported on configurations that vanish on \(A\) or on \(B\), then for \(i\in A\), \(j\in B\) the events \(X_i=1\) and \(X_j=1\) are disjoint, so \(P_i+P_j\le1\). Conversely, if \(\lambda:=\max_AP_i\) and \(\max_BP_j\le1-\lambda\), then the following distribution works: with probability \(\lambda\) draw \(X_i\sim\mathrm{Bernoulli}(P_i/\lambda)\) independently for \(i\in A\) and set \(X_B=0\); otherwise draw \(X_j\sim\mathrm{Bernoulli}(P_j/(1-\lambda))\) for \(j\in B\) and set \(X_A=0\). The marginals are \(P_i\). (ii) \(\mathbb E[X_i+X_j]>1\) forces \(X_i=X_j=1\) at some \(n\). (iii) \(P_i=S_2^{(i)}/S_1\to\theta J^{(i)}/I\), and by Cauchy–Schwarz in \(t_i\) over a support of length at most 1, \(J^{(i)}\le I\). ∎

**Why this is the parity barrier.** A first-moment argument proves "some \(n\) has property \(Q\)" by showing \(\mathbb E[\sum_ic_iX_i]>\rho\) where \(\sum c_ix_i\le\rho\) on every configuration without \(Q\). For \(Q=\)"a prime of each colour", part (i) of Proposition B shows that the data \((P_i)\) cannot do this unless \(\max_AP+\max_BP>1\), and part (ii) shows that this already solves a fixed-gap prime-pair problem (DHL\([2,2]\) for the pair \(\{h_i,h_j\}\)). Selberg's parity principle, in the form Polymath 8b §8 discusses, says sieve-theoretic arguments cannot do that, even under GEH; that is why \(H_1\le6\) is their limit. For one colour the question is "two primes among \(k\) forms", for which \(\sum_iP_i>1\) suffices with every \(P_i\) small, so no single pair has to be forced.

Second-moment and higher-moment block arguments (Banks–Freiberg–Maynard, arXiv:1404.5094, Theorem 4.3; Lau, arXiv:2409.12819, the modified Maynard–Tao proposition of §5) give "at least two of \(M\) blocks contain primes" with \(M\ge9\). We do not choose which blocks those are. With monochromatic blocks, two of any three share a colour; with mixed blocks, the colour of the prime inside a block is not controlled. So these arguments do not force a mixed pair either (ASSERTED: no known argument does).

**Why not gap 2 even for one colour.** Gap 2 needs both of two specific forms to be prime: part (ii) again, now with \(A=\{0\}\), \(B=\{2\}\). Even unconditionally and without clock conditions, the best known gap is 246 (Polymath 8b).

**What can be said about the exact twin shape: Conjecture G.** The model behind every prediction here is "Kummer conditions at different primes are independent, given the residue classes". Combined with Hardy–Littlewood, it gives the constant \(C_G\) of §2. Its local factors are: at 2, \(\tfrac32\) (the split twin \(p+2\) needs a non-square \(r\) when \(p+2\equiv1\pmod4\), probability \(1/2\)); at 3, \(\tfrac13\) (\(3\mid p+1\) always for twins, and both cube conditions cost \(\tfrac23\)); at 5, \(\tfrac5{16}\) (only \(p\equiv2\pmod5\) gives the inert–split shape); and for \(\ell\ge7\) the factor in the display. The shared factor \(p+1=(p+2)-1\) enters only through the joint divisibility \(\ell\mid p+1\). The two Kummer conditions on it are independent (MEASURED at \(10^9\) in the prime-relationships README, §2).

## 7. Step labels

| Step | Label | Source |
| --- | --- | --- |
| Clock = order of \(\varphi^2\); inert and split criteria (Lemmas 3.1–3.3) | PROVED | here |
| Degrees, disjointness, central \(\sigma_0\), ramification (Lemma 3.4) | PROVED | here (Capelli and Kummer theory are standard) |
| Bad event = Frobenius condition (Lemma 3.5) | PROVED | here; CHECKED for all \(p<10^6\) (C1a) |
| Hooley step via \(L_{2t}-2\) (Lemma 3.6) | PROVED | here |
| Golden presieve and admissibility (Def. 3.7, Lemmas 3.8–3.9) | PROVED | here |
| Explicit tuples (490, 482, 544, 540, 1836, 7680, 1680) | CHECKED | `checks/verify_tuples.py` (explicit CRT shifts) |
| Maynard weights, \(S_1,S_2\) asymptotics with \(W\) containing 4 | CITED | Pollack Prop. 3.1 (= Maynard Prop. 4.1), as used by Pollack |
| \(M_{54}>4.00238\), \(M_{41588}>8\), \(M_k\ge\log k-C\) | CITED | Polymath 8b Thm 3.9(vii),(ix),(xi) (computer-assisted for (vii)) |
| Effective Chebotarev under GRH; discriminant bound | CITED | Pollack Thm 2.3 (Lagarias–Odlyzko, Serre), Lemma 2.4 (Serre Prop. 6) |
| Ranges 1–4 bookkeeping, Lemma 3.5 of Pollack, consecutive trick | CITED | Pollack §3.3, §4; adapted lines written out in §5 |
| T0(1), T0(2) | PROVED by citation | Thorner Thm 1.1(2); Polymath 8b Lemma 3.4 (each admissible class \(b\)) |
| T0(3) | CITED | Banks–Freiberg–Turnage-Butterbaugh, arXiv:1311.7003, Cor. 3 (consecutive primes) |
| T1(a)–(c) | PROVED conditional on GRH | new parts here; Pollack/Maynard/Polymath parts CITED, unchanged |
| Proposition B (i)–(iii) | PROVED | here |
| Reading Proposition B as a "barrier" | ASSERTED | parity principle (Polymath 8b §8, informal) |
| T2 (mixed pair at bounded gaps) | NOT PROVED, believed open (ASSERTED) | AIM 2014 problem list; Lau 2409.12819 |
| Conjecture G and its constant | conjecture; MEASURED, not blind | §6, C3 (835 was known beforehand) |
| Novelty of T1(a), T1(b) | not found in print; ASSERTED | no MathSciNet or zbMATH access |
| Densities 0.787275, 0.531411, \(27A/38\) | CITED + MEASURED | Lenstra 1977 Thm 8.1, Moree survey; README §2 |

## 8. Gaps, named precisely

1. **T2 is not proved.** No bounded-gap result with one inert and one split prime, with or without clock conditions, is proved here (at bounded gaps; the unbounded version is trivial). Proposition B proves that first-moment arguments cannot give it without solving a fixed-gap pair problem. That higher-moment arguments cannot give it either is ASSERTED: they produce primes in two of at least nine blocks, which cannot force two colours.
2. **The residue-class reading for T0(2).** Polymath 8b states DHL\([k,2]\) for tuples, but its Lemma 3.4 is stated for each admissible class \(b\bmod W\), so the 490 and 482 follow from the cited lemma (CITED, §4; referee-confirmed).
3. **\(k=50\) in T1 is not claimed.** The \(\varepsilon\)-enlarged simplex (Polymath 8b Thm 3.12) inside Pollack's four ranges was not checked. If it carries over, the inert bound becomes 1680 (tuple certified; ASSERTED only).
4. **The diameters are upper bounds from a heuristic search** (simulated annealing over residue choices), not minimal diameters.
5. **Pollack's proof is used as a black box** except where \(g\) enters. Every such line was rewritten for \(\varphi\) in §5. The parts not rewritten (Maynard's main terms, Pollack's Lemma 3.5, the \(y^{(m)}\) algebra) do not involve \(g\).
6. **Literature not read.** Lenstra 1977, Roskam 2000/2002 and J. Cohen 2006 were not read; nothing here depends on them. Castillo–Hall–Lemke Oliver–Pollack–Thompson (arXiv:1403.5808) treats prime elements of \(\mathcal O_K\), not rational primes with prescribed Frobenius, and was not needed. The referee found no prior T1(a) or T1(b) in print (ASSERTED; no MathSciNet or zbMATH access); T1(b) is bounded gaps between primes with a Fibonacci primitive root.
7. **Polymath's \(M_{54}\) bound** is computer-assisted (CITED, not re-verified).

## 9. Numerical checks (preregistered)

**Custody.** Predictions came from `checks/predict.py`, which uses only an own sieve and the factorizations of \(p\pm1\) and never reads an order. They are in `checks/prereg/predictions.json`, with the text in `checks/prereg/PREREG.md`. The sha256 hashes in `checks/prereg/SHA256.txt` (5edfb044… PREREG.md, be25810d… predictions.json, c9d12442… predict.py) were taken at 2026-12-02T01:23:35Z and committed as `9136c14` before `checks/measure.py` read the `ord_C` column of `prime-atlas/primes_1e6.csv.gz`. Laptop only, single process; predict 1.4 s, measure about 3 s. **Blindness:** the count 835 (C3, IS twins) was known beforehand; the rest was not looked at.

**C1. The Kummer description (Lemmas 3.2–3.5).**
- C1a (CHECKED): maximality recomputed from the Frobenius criteria in \(\mathbb F_p\), \(\mathbb F_{p^2}\) (\(\varphi^{(p^2-1)/\ell}\), \(r^{(p-1)/\ell}\), \(r^{(p-1)/2}\)) agrees with the table for all 78,495 primes \(7\le p<10^6\): 0 mismatches. The odd bad sets also agree with those read from \(v_\ell(\operatorname{ord}_pC)<v_\ell(p\mp1)\): 0 mismatches.
- C1b (MEASURED): Chebotarev counts of \(\operatorname{Frob}=\sigma_0\) (inert) and \(\operatorname{Frob}=1\) (split), against \(\pi/(2\ell(\ell-1))\) (split at \(\ell=5\): \(\pi/20\); inert at \(\ell=5\): 0):

| \(\ell\) | inert: measured / predicted (z) | split: measured / predicted (z) |
| --- | --- | --- |
| 3 | 6,565 / 6,541.3 (+0.31) | 6,504 / 6,541.3 (−0.48) |
| 5 | 0 / 0 | 3,929 / 3,924.8 (+0.07) |
| 7 | 918 / 934.5 (−0.54) | 921 / 934.5 (−0.44) |
| 11 | 357 / 356.8 (+0.01) | 368 / 356.8 (+0.59) |
| 13 | 276 / 251.6 (+1.54) | 232 / 251.6 (−1.24) |

- C1c (MEASURED, linear disjointness): \(\varphi\) is a cube in \(\mathbb F_{p^2}\) for 0.3341 of the 19,649 inert \(p\equiv2\pmod3\) (z = +0.23). It is a cube in \(\mathbb F_p\) for 0.3319 of the 19,595 split \(p\equiv1\pmod3\) (z = −0.42). The rate does not depend on \(p\bmod8\), \(p\bmod5\) or \(p\bmod7\): 48-cell \(\chi^2\) gives \(p\)-values 0.95 and 0.97.

**C2. Maximal density in the tuples' residue classes** (classes forced up to \(D_0\); prediction \(\prod_{\ell>D_0,\ell\ne5}(1-1/(\ell(\ell-1)))\) and the per-prime model):

| Classes | \(D_0\) | primes | maximal | measured fraction | predicted | z (model) |
| --- | --- | --- | --- | --- | --- | --- |
| I: \(7,13\bmod30\), \(p\not\equiv-1\bmod\ell\) | 5 | 19,636 | 18,558 | 0.9451 | 0.9447 | +0.38 |
| I | 13 | 13,472 | 13,243 | 0.9830 | 0.9830 | +0.11 |
| I | 31 | 10,595 | 10,532 | 0.9941 | 0.9937 | +0.47 |
| S: \(59\bmod60\), \(p\not\equiv1\bmod\ell\) | 5 | 4,917 | 4,640 | 0.9437 | 0.9447 | −0.45 |
| S | 13 | 3,378 | 3,326 | 0.9846 | 0.9830 | +0.67 |
| S | 31 | 2,665 | 2,647 | 0.9932 | 0.9937 | −0.31 |

This is the presieve at work: forcing the classes removes the loss at every \(\ell\le D_0\), and the remaining loss is the predicted tail. The proof of T1 needs the tail to vanish as \(D_0\to\infty\), and it does: 5.5%, 1.7%, 0.6%.

**C3. Pairs \((p,p+h)\), both golden-maximal.**

| Pair class | prime pairs | both maximal | per-prime model | z | HL–Kummer | ratio |
| --- | --- | --- | --- | --- | --- | --- |
| inert–split twins (\(h=2\), the certificate) | 2,734 | 835 | 804.0 ± 23.1 | +1.34 | 810.5 | 1.030 |
| split–inert twins | 2,736 | 1,470 | 1,445.5 ± 24.3 | +1.01 | 1,449.5 | 1.014 |
| split–split twins | 2,697 | 659 | 631.6 ± 22.0 | +1.25 | 644.2 | 1.023 |
| inert–inert, T1 classes, \(h=6\) | 2,733 | 2,480 | 2,473.2 ± 14.8 | +0.46 | 2,488.7 | 0.997 |
| inert–inert, T1 classes, \(h=30\) | 5,525 | 4,871 | 4,864.4 ± 23.3 | +0.28 | 4,841.0 | 1.006 |
| inert–inert, T1 classes, \(h=36\) | 2,752 | 2,516 | 2,493.2 ± 14.8 | +1.55 | 2,489.7 | 1.011 |

All 25 preregistered criteria pass: \(|z|\le3\) per test, HL within \(3/\sqrt{\text{pred}}+3\%\), and the both-maximal fraction within \(3\sigma\) of the HL Kummer ratio.

**Post-hoc remark (ASSERTED reading).** The three twin classes all come out high: z = +1.34, +1.01 and +1.25, about +2.1 combined. At \(10^9\) the same per-prime model on all twins gave 1,205,862 against 1,206,115.8 (z = −0.31; `prime-relationships/results/summary_1e9.json`, C4_model_1e9). I read the \(10^6\) excess as noise and did not pursue it.

**Small examples.** Certified twins (Conjecture G) begin (17, 19), (1487, 1489), (1607, 1609), (3257, 3259). (107, 109) is not one: \(\operatorname{ord}_{107}C=36\). Inert maximal pairs at distance 6 in the T1 classes begin (7, 13), (37, 43), (67, 73), (97, 103). Split maximal pairs \(\equiv59\pmod{60}\) at distance 60 begin (179, 239), (359, 419).

## 10. The explicit tuples

T1(a), inert, \(k=54\), diameter 1836 (forms \(n+h\) with \(n\equiv7\pmod{30}\); the full CRT shift \(\nu\) modulo \(4\prod_{3\le\ell\le109}\ell\) is in `checks/results/tuple_certificates.json`):

0, 6, 30, 36, 96, 120, 126, 216, 240, 300, 306, 330, 390, 426, 450, 456, 510, 516, 546, 576, 630, 660, 666, 720, 756, 810, 846, 876, 930, 966, 996, 1020, 1056, 1086, 1140, 1170, 1176, 1206, 1230, 1290, 1356, 1380, 1386, 1470, 1560, 1590, 1626, 1680, 1686, 1710, 1770, 1776, 1800, 1836.

T0(2), inert, \(k=50\), diameter 490 (\(n\equiv7\pmod{30}\)): 0, 6, 10, 16, 30, 40, 46, 60, 66, 70, 76, 90, 96, 100, 126, 130, 136, 150, 160, 166, 180, 186, 196, 216, 220, 226, 240, 250, 270, 276, 280, 286, 306, 310, 336, 346, 370, 376, 390, 396, 406, 420, 426, 430, 450, 460, 466, 480, 486, 490.

T0(2), split, \(k=50\), diameter 482 (\(n\equiv29\pmod{30}\)): 0, 2, 12, 20, 30, 32, 42, 50, 60, 62, 72, 90, 102, 110, 120, 132, 140, 152, 162, 170, 182, 210, 212, 222, 230, 240, 242, 260, 270, 272, 282, 300, 302, 342, 350, 362, 372, 380, 390, 392, 410, 420, 432, 440, 450, 452, 462, 470, 480, 482.

The split T1 tuple (diameter 7680) and the \(k=54\) T0 tuples are in `checks/results/`.

## 11. Files

| File | What it is |
| --- | --- |
| `checks/tuples.py`, `checks/tuples_sa.py` | patterns of Definition 3.7, greedy and simulated-annealing searches, validity check |
| `checks/verify_tuples.py` → `checks/results/tuple_certificates.json` | independent CRT certificate for every tuple |
| `checks/results/tuple_*.json` | the tuples |
| `checks/predict.py` → `checks/prereg/predictions.json` | formula-only predictions |
| `checks/prereg/PREREG.md`, `checks/prereg/SHA256.txt` | preregistration and hashes (commit `9136c14`) |
| `checks/measure.py` → `checks/results/measure.json`, `checks/results/measure.out` | measurement against the \(10^6\) table |

Data: `/Users/jakeholl/domains/prime-spf-exploration/2026-12-01/prime-atlas/primes_1e6.csv.gz`. Background facts (certificate theorem, densities, 10⁹ independence): `/Users/jakeholl/domains/prime-spf-exploration/2026-12-01/prime-relationships/README.md` and the 109 Atlas page 11.

## References

- P. Pollack, *Bounded gaps between primes with a given primitive root*, Algebra & Number Theory 8 (2014), 1769–1786. The proof of T1 uses Theorem 2.3, Lemma 2.4, Proposition 3.1, Lemma 3.3, Proposition 3.4, Lemma 3.5, §3.3, and Theorem 4.1. [arXiv:1404.4007v3](https://arxiv.org/abs/1404.4007v3)
- R. C. Baker, P. Pollack, *Bounded gaps between primes with a given primitive root, II*, arXiv:1407.7186 (read for context: sets of bases and elliptic analogues; not used).
- J. Maynard, *Small gaps between primes*, Ann. of Math. 181 (2015); arXiv:1311.4600. Prop. 4.1 via Pollack.
- D. H. J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes*, Res. Math. Sci. 1 (2014); arXiv:1407.4897. Lemma 3.4, Thms 3.8, 3.9(vii),(ix),(xi), 3.12, 3.13(i), Thm 3.3 (\(H(50)=246\), \(H(54)=270\)), §8 (parity).
- J. Thorner, *Bounded gaps between primes in Chebotarev sets*, Res. Math. Sci. 1 (2014); arXiv:1401.6677. Thm 1.1.
- W. D. Banks, T. Freiberg, J. Maynard, *On limit points of the sequence of normalized prime gaps*, Proc. LMS (2016); arXiv:1404.5094. Thm 4.3.
- W. D. Banks, T. Freiberg, C. L. Turnage-Butterbaugh, *Consecutive primes in tuples*, Acta Arithmetica 167 (2015), 261–266, Corollary 3. [arXiv:1311.7003v3](https://arxiv.org/abs/1311.7003v3)
- C. F. Lau, *Residue class patterns of consecutive primes*, Theorem 1.5 and §5. Finds residue patterns among subsequences of the supplied residue sequence. [arXiv:2409.12819v2](https://arxiv.org/abs/2409.12819v2)
- AIM workshop "Bounded gaps between primes" (Nov 2014), open-problem list (Pollack, Maynard, Freiberg); read via a Wayback snapshot of 2024-11-22.
- P. Moree, *Artin's primitive root conjecture – a survey*, arXiv:math/0412262. Sections "Variants for quadratic fields" and item 24 (Fibonacci primitive roots; Lenstra 1977 Thm 8.1; Sander 1990).
- C. Hooley, *On Artin's conjecture*, J. reine angew. Math. 225 (1967) (via Pollack).
- H. W. Lenstra, Jr., *On Artin's conjecture and Euclid's algorithm in global fields*, Invent. Math. 42 (1977) (via Moree; not read).
