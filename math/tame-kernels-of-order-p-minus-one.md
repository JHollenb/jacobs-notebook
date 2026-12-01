# Real quadratic fields $\mathbb Q(\sqrt p)$ whose tame kernel has order $p-1$

## Abstract

For a prime $p$ let $\mathcal O_p$ be the ring of integers of $\mathbb Q(\sqrt p)$ and $K_2(\mathcal O_p)$ its tame kernel, a finite abelian group. We prove that $|K_2(\mathcal O_p)|=p-1$ holds for exactly three primes, $p=5$, $109$ and $197$. The proof combines the Birch–Tate formula, which is a theorem for real abelian fields, with an elementary lower bound $|K_2(\mathcal O_p)|\ge D^{3/2}/15$ in terms of the discriminant $D$ and an exact computation of generalized Bernoulli numbers for the finitely many primes below $225$. Of the three primes, only $109$ splits the polynomial $X^2-X-1$ into two distinct linear factors modulo $p$.

## Problem

The tame kernel of a real quadratic field grows roughly like $D^{3/2}$, while $p-1$ grows linearly, so the equation $|K_2(\mathcal O_p)|=p-1$ can only hold for small $p$. The question is to find all solutions and to prove that the list is complete.

## Main result

**Theorem 1.** Let $p$ be a prime and $\mathcal O_p$ the ring of integers of $\mathbb Q(\sqrt p)$. Then
$$
|K_2(\mathcal O_p)|=p-1\iff p\in\{5,109,197\}.
$$
Among these three primes, $X^2-X-1$ has two distinct roots modulo $p$ only for $p=109$.

The only external input is the Birch–Tate formula for real quadratic fields (stated as (BT) below, with references). The rest of the proof is complete here, with one finite computation (Step 3) labeled as such.

**Proposition 2 (lower bound).** With $D$ the discriminant of $\mathbb Q(\sqrt p)$, $|K_2(\mathcal O_p)|\ge D^{3/2}/15$ for every prime $p$.

## Setup and notation

Let $p$ be a prime, $F=\mathbb Q(\sqrt p)$, and $D$ its discriminant: $D=p$ if $p\equiv1\pmod4$, $D=4p$ if $p\equiv3\pmod4$, and $D=8$ if $p=2$. Let $\chi$ be the primitive real Dirichlet character of conductor $D$ attached to $F$ (the Kronecker symbol $(D/\cdot)$). It is even, since $F$ is real. Write
$$
B_{2,\chi}=D\sum_{a=1}^{D}\chi(a)\,B_2(a/D),\qquad B_2(x)=x^2-x+\tfrac16,
$$
for the second generalized Bernoulli number. Since $\chi$ is even and nontrivial, $\sum_a\chi(a)=0$ and $\sum_{a=1}^D\chi(a)a=\tfrac12\sum_a\chi(a)\bigl(a+(D-a)\bigr)=0$, so
$$
B_{2,\chi}=\frac1D\sum_{a=1}^{D}\chi(a)\,a^2 .\tag{1}
$$

Let $w_2(F)$ be the largest integer $m$ such that $\mathrm{Gal}(F(\zeta_m)/F)$ has exponent dividing $2$.

**Birch–Tate formula (BT).** For a totally real abelian number field $F$, $|K_2(\mathcal O_F)|=w_2(F)\,|\zeta_F(-1)|$. The odd part follows from the main conjecture of Iwasawa theory [MW84; Wi90]; the 2-part is proved for real abelian fields in Kolster's appendix to [RW00].

## Proof

### Step 1. $w_2(F)$ for real quadratic $F$

**Lemma 3.** For a real quadratic field $F$, $w_2(F)=24$, except $w_2(\mathbb Q(\sqrt2))=48$ and $w_2(\mathbb Q(\sqrt5))=120$.

*Proof.* $w_2$ is a product of prime powers $\ell^n$, and $\ell^n\mid w_2$ if and only if $\mathrm{Gal}(F(\zeta_{\ell^n})/F)$ has exponent dividing 2. This group is a subgroup of $(\mathbb Z/\ell^n)^\times$ of index at most $[F:\mathbb Q]=2$.

*Odd $\ell$.* $(\mathbb Z/\ell^n)^\times$ is cyclic, so the subgroup is cyclic, and a cyclic group has exponent dividing 2 only if its order is at most 2. Its order is at least $\varphi(\ell^n)/2$, so $\varphi(\ell^n)\le4$, i.e. $\ell^n\in\{3,5\}$. The value $3$ always works, since $[\mathbb Q(\zeta_3):\mathbb Q]=2$. The value $5$ works if and only if $[F(\zeta_5):F]\le2$, i.e. $F\subset\mathbb Q(\zeta_5)$, i.e. $F=\mathbb Q(\sqrt5)$.

*$\ell=2$.* $(\mathbb Z/8)^\times\cong(\mathbb Z/2)^2$, so $8\mid w_2$ always. $(\mathbb Z/16)^\times\cong\mathbb Z/2\times\mathbb Z/4$ has order 8. If $[F(\zeta_{16}):F]=8$ the Galois group is all of it and has an element of order 4. Otherwise $F\subset\mathbb Q(\zeta_{16})$, so $F=\mathbb Q(\sqrt2)$ (the only real quadratic subfield), and the Galois group is the subgroup $\{1,7,9,15\}$ fixing $\sqrt2=\zeta_8+\zeta_8^{-1}$, which has exponent 2. For $32$, $(\mathbb Z/32)^\times\cong\mathbb Z/2\times\mathbb Z/8$, and every subgroup of index at most 2 contains an element of order at least 4. So the 2-part is $8$, or $16$ for $F=\mathbb Q(\sqrt2)$. ∎

### Step 2. The formula and the lower bound

By the factorization $\zeta_F(s)=\zeta(s)L(s,\chi)$ and the classical values $\zeta(-1)=-\tfrac1{12}$ and $L(-1,\chi)=-B_{2,\chi}/2$ [Wa97, Thm. 4.2],
$$
\zeta_F(-1)=\frac{B_{2,\chi}}{24},\qquad\text{so by (BT)}\qquad |K_2(\mathcal O_p)|=\frac{w_2(F)}{24}\,B_{2,\chi}.\tag{2}
$$
In particular $B_{2,\chi}>0$ and $|K_2(\mathcal O_p)|\ge B_{2,\chi}$.

The functional equation of $L(s,\chi)$ for an even primitive real character of conductor $D$, whose Gauss sum is $\sqrt D$, gives [Wa97, Ch. 4]
$$
B_{2,\chi}=\frac{D^{3/2}}{\pi^2}\,L(2,\chi).\tag{3}
$$
The Euler product converges absolutely at $s=2$, and each factor satisfies $(1-\chi(q)q^{-2})^{-1}\ge(1+q^{-2})^{-1}$, so
$$
L(2,\chi)\ge\prod_q\frac1{1+q^{-2}}=\frac{\zeta(4)}{\zeta(2)}=\frac{\pi^2}{15}.
$$
With (3) this gives $B_{2,\chi}\ge D^{3/2}/15$, and with (2) it proves Proposition 2.

### Step 3. Completing the proof

*Case $p=2$ or $p\equiv3\pmod4$.* Here $D=8$ or $D=4p$. For $p=2$, $8^{3/2}/15>1.5>1=p-1$. For odd $p$, $(4p)^{3/2}/15=\tfrac8{15}p^{3/2}>p>p-1$ as soon as $\sqrt p>15/8$, which holds for all $p\ge3$. So $|K_2|>p-1$.

*Case $p\equiv1\pmod4$, $p\ge225$.* Here $D=p$, and $f(x)=x^{3/2}/15-x+1$ has $f'(x)=x^{1/2}/10-1>0$ for $x>100$ and $f(225)=225-224=1>0$. So $|K_2|\ge p^{3/2}/15>p-1$.

*Case $p\equiv1\pmod4$, $p<225$ (finite computation).* For the 21 primes $5,13,17,\dots,197$, formula (1) and (2) are evaluated in exact rational arithmetic (Checks). The values of $|K_2(\mathcal O_p)|$ are:

| $p$ | 5 | 13 | 17 | 29 | 37 | 41 | 53 | 61 | 73 | 89 | 97 | 101 | **109** | 113 | 137 | 149 | 157 | 173 | 181 | 193 | **197** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\lvert K_2\rvert$ | **4** | 4 | 8 | 12 | 20 | 32 | 28 | 44 | 88 | 104 | 136 | 76 | **108** | 144 | 192 | 140 | 172 | 156 | 228 | 392 | **196** |

So $|K_2|=p-1$ exactly for $p=5,109,197$. (For $p=5$, $B_{2,\chi}=4/5$ and $w_2/24=5$.)

*The golden splitting.* $X^2-X-1$ has discriminant $5$, so it has two distinct roots modulo an odd prime $p\ne5$ if and only if $\left(\frac5p\right)=1$, i.e. $p\equiv\pm1\pmod5$. At $p=5$ it is $(X-3)^2$. We have $109\equiv-1$ and $197\equiv2\pmod5$. ∎

## Checks

**Finite computation (Step 3) and spot checks.** The script [checks/tame-kernels-of-order-p-minus-one/check.py](checks/tame-kernels-of-order-p-minus-one/check.py) computes $|K_2(\mathcal O_p)|=\frac{w_2}{24}B_{2,\chi}$ from (1) in exact rational arithmetic for all primes $p<250$, confirms that every value is a positive integer, that the solutions of $|K_2|=p-1$ below 225 are exactly 5, 109, 197, that $B_{2,\chi}\ge D^{3/2}/15$ for all $p<1000$, and that (3) agrees with a truncated $L$-series at $p=3,5,7,13,109,197$ (the printed values agree to six decimals; the script's tolerance is 1%). It runs in under one second with Python 3.10 and sympy (used only for `primerange`):

```
cd math/checks/tame-kernels-of-order-p-minus-one && python3 check.py
```

Selected output: `primes p < 225 with |K2| = p - 1: [5, 109, 197]`, `p=109 D=109 B=108.000000 D^1.5 L(2)/pi^2=108.000001`, `ALL CHECKS PASSED`.

**Published table (not re-checked here).** Lim and Qin [LQ25, Table 1] tabulate $|K_2(\mathcal O_F)|$ for real quadratic fields of discriminant at most 501. An earlier reading of that table (not repeated for this note) found $|K_2|=108=2^2\cdot3^3$ at $D=109$ and, among prime discriminants $D\equiv1\pmod4$, $|K_2|=D-1$ only at $D=5,109,197$, in agreement with the computation above.

## Scope and remarks

**What is proved and what is cited.** Everything except (BT) and the classical values of $\zeta(-1)$, $L(-1,\chi)$ and the functional equation (3) is proved here. The step $p<225$ is a finite exact computation with a reproduction recipe. If one does not want to rely on the 2-part of (BT), the argument still proves that the odd part of $|K_2(\mathcal O_p)|$ equals the odd part of $\frac{w_2}{24}B_{2,\chi}$, which is not enough for the equation $|K_2|=p-1$; the full Birch–Tate formula is used.

**The group structure is not determined here.** Theorem 1 is about the order. At $p=109$ the order is $108=2^2\cdot3^3$; we do not determine the group structure of $K_2(\mathcal O_{109})$.

**Why the answer is finite.** Proposition 2 shows $|K_2(\mathcal O_p)|\gg p^{3/2}$, so any equation $|K_2(\mathcal O_p)|=f(p)$ with $f(p)=o(p^{3/2})$ has finitely many solutions with an explicit bound. The particular target $p-1$ was chosen because it is the order of $\mathbb F_p^\times$; the coincidence $|K_2(\mathcal O_p)|=|\mathbb F_p^\times|$ has no structural explanation that we know of, and nothing here suggests one.

**Literature status.** The ingredients are classical: the Birch–Tate formula [MW84; Wi90; RW00], the values of $L$-functions at negative integers and the functional equation [Wa97], and tables of tame kernels of real quadratic fields [LQ25]. Deng and Li [DL23] use the Birch–Tate formula to determine 2-primary parts of $K_2$ for real quadratic fields. We looked for a statement that $5$, $109$ and $197$ are the only primes with $|K_2(\mathcal O_{\mathbb Q(\sqrt p)})|=p-1$ in the abstract and table of [LQ25] and by web search (which also turned up [DL23], whose abstract concerns 2-primary parts only), and did not find one. We did not search MathSciNet or zbMATH, and we did not read [DL23] in full. The completeness statement is an easy consequence of known results and may well be known; we do not claim it is new.

## References

- [DL23] Y. Deng, Y. Li, *An application of Birch–Tate formula to tame kernels of real quadratic number fields*, arXiv:2307.05895 (2023).
- [LQ25] M. F. Lim, C. Qin, *On even $K$-groups of rings of integers of real abelian fields*, arXiv:2509.13796 (2025), Table 1.
- [MW84] B. Mazur, A. Wiles, *Class fields of abelian extensions of $\mathbb Q$*, Invent. Math. 76 (1984) 179–330.
- [RW00] J. Rognes, C. Weibel, *Two-primary algebraic $K$-theory of rings of integers in number fields*, with an appendix by M. Kolster, J. Amer. Math. Soc. 13 (2000) 1–54.
- [Wa97] L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Graduate Texts in Mathematics 83, Springer, 1997, Chapter 4.
- [Wi90] A. Wiles, *The Iwasawa conjecture for totally real fields*, Ann. of Math. 131 (1990) 493–540.
