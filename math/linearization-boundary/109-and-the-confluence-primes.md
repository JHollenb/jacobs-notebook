# 109 and the Confluence Primes

Jacob Hollenbeck

November 30, 2026

Companion to [The Linearization Boundary](linearization-boundary-paper.md). Theorem and section numbers without a document name refer to that paper.

## Summary

The prime 109 is the running example of the main paper and of the program behind it. This note explains why, and states how much of that choice is mathematics and how much is selection. Five traits that 109 has are written as tests that make sense for any prime. The first three, a fourth root of unity in $\mathbb F_p$, a golden ratio whose two roots are both primitive, and $p-1=2^a3^b$, define the **structural family**. Its smallest member is 109, and it continues 3889, 10369, 139969, 839809, 1179649, 5038849, with 148 members below $10^{150}$ and no sign of thinning. The remaining two traits, a short base-6 power relation with 6 primitive and a tame kernel of order $p-1$, each hold together with the structural traits only at 109, and we prove this for every prime. Those two traits were taken from 109, so its uniqueness under them is partly built in. Section 8 proves the Gaussian-integer facts that T1 alone provides, namely the factorization $109=(3+10i)(3-10i)$, the shell of $4(k+1)$ Gaussian integers of norm $109^k$, and the ranks of that shell along cyclic lines. The structure that the main paper proves holds at every odd prime. 109 supplies the data on which it is evaluated: the smallest prime at which the golden matrix has the longest possible split period $(p-1)/2$, which is even, so that $-I$ is a power of it, with $k=1$ and with periods of split elements built only from 2s and 3s.

## 1. Why a Separate Note

Every theorem in Sections 2–4 of the main paper holds at every odd prime, and Theorem 4.1 depends on the prime only through the period data $h$, $k$ and the type. Nothing there requires 109. Yet the computations, the counts of hidden two-dimensional sectors and the examples are all at 109, and a reader is entitled to ask whether the prime was chosen because something special happens there. Two answers are possible. One is numerology, in which 109 is claimed to carry structure that other primes lack. The other is that 109 is a convenient example, the smallest prime at which several independently useful properties coincide. This note gives the evidence for the second answer and the precise sense in which 109 is distinguished.

## 2. Definitions

Let $p$ be an odd prime, $\varphi=(1+\sqrt5)/2$, and call the roots of $X^2-X-1$ modulo $p$ the *golden roots*. Write $C=\left(\matrix{2&1\cr 1&1}\right)$, whose eigenvalues modulo $p$ are the squares of the golden roots.

| Trait | Test at $p$ | At 109 |
|---|---|---|
| T1 | $p\equiv1\pmod4$ | $109=4\cdot27+1$ |
| T2 | $p\equiv\pm1\pmod5$ and both golden roots are primitive roots modulo $p$ | roots $11$ and $99$, both of order $108$ |
| T3 | $p-1=2^a3^b$ with $a\ge2$, $b\ge1$ | $108=2^2\cdot3^3$ |
| T4 | $6$ is a primitive root modulo $p$, and $6^j=c\\,(p-1)$ with $j=\max(a,b)$ and $c\le3$ | $6^3=216=2\cdot108$, so $6^3\equiv-2\pmod{109}$ |
| T5 | $\lvert K_2(\mathcal O_{\mathbb Q(\sqrt p)})\rvert=p-1$ | $\lvert K_2\rvert=108$ |

T4 presupposes T3, since $j$ is defined from the exponents of $p-1$.

**Definition.** The *structural family* is the set of primes satisfying T1, T2 and T3. A *confluence prime* is a member of the structural family that also satisfies T4 or T5.

The name records that the traits are independently motivated and that the interest lies in their coincidence at one prime. None of the traits is new mathematics.

## 3. Elementary Facts About the Traits

**Lemma 3.1 (T2 implies T1).** Let $p\equiv\pm1\pmod5$ and let $g$ be one golden root, so the other is $-g^{-1}$. Both are primitive if and only if $g$ is primitive and $p\equiv1\pmod4$. Consequently T2 holds if and only if $p\equiv1\pmod4$ and $p\ne5$ has a Fibonacci primitive root, a primitive root $g$ with $g^2\equiv g+1$. This is due to Shanks (Section 10).

*Proof.* Let $g$ be primitive. Then $-1=g^{(p-1)/2}$ and $-g^{-1}=g^{(p-3)/2}$, which is primitive if and only if $\gcd((p-3)/2,p-1)=1$. Since $p-1-2\cdot\frac{p-3}2=2$, this gcd divides $2$, and it equals $1$ if and only if $(p-3)/2$ is odd, that is, $p\equiv1\pmod4$. $\square$

**Lemma 3.2 (Golden splitting on Pierpont primes).** Let $p=2^a3^b+1$ be prime with $b\ge1$. Then $p\not\equiv1\pmod5$, and the golden roots exist in $\mathbb F_p$ if and only if $a+3b\equiv3\pmod4$. If $b=0$, so that $p$ is a Fermat prime, the golden roots are never two distinct roots in $\mathbb F_p$. So requiring $b\ge1$ or $b\ge0$ in T3 defines the same family.

*Proof.* Modulo $5$, $3\equiv2^3$ and $2$ has order $4$, so $2^a3^b\equiv2^{a+3b}$ and $p\equiv2^{a+3b}+1$ takes the values $2,3,0,4$ for $a+3b\equiv0,1,2,3\pmod4$. The roots exist if and only if $p\equiv\pm1\pmod5$, and only $p\equiv4$ occurs. The class $a+3b\equiv2$ gives $5\mid p$. A Fermat prime has $a\in\\{1,2\\}$ or $a$ a power of $2$ at least $4$. These give $p=3$, $p=5$, or $p\equiv2\pmod5$, and none of them is $\pm1$ modulo $5$; at $p=5$ the polynomial $X^2-X-1\equiv(X-3)^2$ has a double root, which T2 excludes. $\square$

**Lemma 3.3 (Primitivity on Pierpont primes).** If $p-1=2^a3^b$ with $a,b\ge1$, then $g\in\mathbb F_p^\times$ is primitive if and only if it is neither a square nor a cube.

*Proof.* $g$ is primitive if and only if $g^{(p-1)/q}\ne1$ for each prime $q\mid p-1$, and here $q\in\\{2,3\\}$. $\square$

**Lemma 3.4 (What T1 and T2 give the golden matrix).** If T2 holds, then $C$ is a split element at $p$ with $h_p=(p-1)/2$, which is even by Lemma 3.1. Its half-period satisfies $C^{(p-1)/4\cdot p^{\max(0,e-k)}}\equiv-I\pmod{p^e}$ at every level, with Weil lift a phase times spatial parity (Theorem 3.6), and at $e=k+1$ it carries $p^{e-k}-1=p-1$ hidden eigenvalue pairs of multiplicity $(p-1)p^{k-1}/h_p=2p^{k-1}$ (Theorem 4.6(4)). When $k=1$ this is $2(p-1)$ hidden two-dimensional sectors at $p^2$.

*Proof.* The eigenvalues of $C$ modulo $p$ are the squares of the golden roots, each of order $(p-1)/2$ when the roots are primitive. The rest is Theorems 3.6 and 4.6 with this $h$. $\square$

At 109 this gives $h=54$, the half-period $C^{27\cdot109^{e-1}}\equiv-I$, and $216$ hidden two-dimensional sectors at $109^2$, the numbers quoted in Section 6.1 of the main paper. The threshold is $k_p=v_p(F_{2h_p})$ (Section 6.1), which is $1$ unless $p$ is a Wall–Sun–Sun prime; none is known.

## 4. What Each Trait Does in the Main Paper

The traits do not make the tower theorem true; Theorem 4.1 holds at every odd prime. They decide which optional features the running example exhibits.

| Trait | Where it is used | What happens without it |
|---|---|---|
| T1 | Regime I of Theorem 5.2 over $\mathbb F_p$ needs $\zeta_4\in\mathbb F_p$; Corollary 3.9 has $\epsilon_p=1$; reversors of null elements exist modulo $p^e$ only when $p\equiv1\pmod4$ (Theorem 4.6(1)); Section 8 collects the number theory that T1 gives by itself | the ordinary two-copy construction of Theorem 5.2 has no $\zeta_4$ in $\mathbb F_p$, though $u^2+v^2$ is still surjective and Corollary 3.9 still applies, with $\epsilon_p=-1$ ($P_2=0.9415$ at $p=7$) |
| T2 | the golden matrix has the longest possible split period $(p-1)/2$, which is even, so $-I$ is a power of $C$ (Lemma 3.4) | the period is a proper divisor, and it may be odd, in which case there is no half-period identity and half as many pairs of sectors |
| T3 | every split period divides $2^a3^b$, so all cyclic subgroups of the reduction have orders built from 2s and 3s | none of the theorems changes; the lattice of divisors of the period is different |
| T4 | the base-6 digit arithmetic in *109 and a Mathematics of Hidden Information* | not used in the main paper |
| T5 | the $K$-theory side of the program | not used in the main paper |

So T1–T3 are the structural traits for the main paper's examples, and T4 and T5 connect the same prime to other parts of the program. Note one correction to earlier drafts: the three reduction types do not depend on T3. They exist at every prime $p\ge5$, with maximal lengths $p-1$, $p$ (and $2p$), and $p+1$ (Theorem 3.5). At 109 these are 108, 109 and 110.

## 5. Results of the Search

The [search script](verification/confluence_prime_search.py) tests every prime below $10^6$ and every prime $2^a3^b+1$ with $a\ge2$, $b\ge1$ below $10^{60}$, in exact integer arithmetic. Primitivity uses the standard test with $p-1$ factored, so every reported member of the structural family is certified prime by a golden root of full order (a Lucas certificate).

| Condition | Primes below $10^6$ | Smallest | Pierpont primes below $10^{60}$ |
|---|---|---|---|
| T1 | 39,175 | 5 | |
| T2 | 6,968 (8.9% of primes) | 41 | 51 of 446 |
| T3 | 30 | 13 | all 446 |
| T1 ∧ T2 ∧ T3 (structural family) | 5: 109, 3889, 10369, 139969, 839809 | **109** | 51 |
| T3 ∧ T4 | 2: 13, 109 | 13 | |
| T1 ∧ T2 ∧ T3 ∧ T4 | 1: 109 | **109** | only 109 |
| T5 | 3 among **all** primes: 5, 109, 197 | 5 | |
| T5 ∧ golden split | 1 among all primes: 109 | **109** | |

The search scans from 7, so its output counts 39,174 primes with T1; with 5 the count is 39,175. The primes below 400 with T2 are 41, 61, 109, 149, 241, 269 and 389. Without T3, the smallest primes with T1 and T2 are 41 and 61, where the golden periods are 20 and 30, both even, so these primes also have an even period, as 109 does. T3 is what puts 109 first, and it is a choice.

The golden-matrix data at the first members, computed by [confluence_clock_data.py](verification/confluence_clock_data.py):

| $p$ | $p-1$ | $h_p$ | $k_p$ | golden roots | order of 6 |
|---|---|---|---|---|---|
| 41 | $2^3\cdot5$ | 20 | 1 | 7, 35 | 40 |
| 61 | $2^2\cdot3\cdot5$ | 30 | 1 | 18, 44 | 60 |
| **109** | $2^2\cdot3^3$ | **54** | **1** | **11, 99** | **108** |
| 3889 | $2^4\cdot3^5$ | 1944 | 1 | 1451, 2439 | 648 |
| 10369 | $2^7\cdot3^4$ | 5184 | 1 | 993, 9377 | 1728 |
| 139969 | $2^6\cdot3^7$ | 69984 | 1 | 18688, 121282 | 5832 |
| 839809 | $2^7\cdot3^8$ | 419904 | 1 | 365267, 474543 | 419904 |
| 1179649 | $2^{17}\cdot3^2$ | 589824 | 1 | 210861, 968789 | 196608 |
| 5038849 | $2^8\cdot3^9$ | 2519424 | 1 | 2019323, 3019527 | 93312 |

At every row the golden matrix is split with $h_p=(p-1)/2$, $C^{h_p/2}\equiv-I$, and $2(p-1)$ hidden two-dimensional sectors at $p^2$. Among the family rows, 6 is primitive only at 109.

**Growth.** Every family member is a Pierpont prime. The [growth script](verification/confluence_family_growth.py) lists every prime $2^a3^b+1$ with $a\ge2$, $b\ge1$ below $10^{150}$ and splits T2 into its conditions using Lemmas 3.2 and 3.3.

| Measured below $10^{150}$ | Count | Fraction | Naive expectation |
|---|---|---|---|
| Pierpont primes ($a\ge2$, $b\ge1$) | 1,168 | | |
| in classes $a+3b\equiv0,1,3\pmod4$ | 400, 371, 397 | | equal thirds |
| golden split | 397 | 0.340 of all | 1/3 |
| golden root not a square | 208 | 0.524 of split | 1/2 |
| golden root not a cube | 273 | 0.688 of split | 2/3 |
| **structural family** | **148** | **0.127 of all** | **1/9 = 0.111** |

The family count is 1.7 standard deviations above the naive $1/9$. Per 25-digit band the member counts are 24, 16, 20, 36, 24 and 28. The Pierpont primes number 560 below $10^{75}$ and 1,168 below $10^{150}$, the doubling expected from the standard heuristic that their count grows linearly in $\log N$. The square condition is not a congruence condition over all primes: for $p\equiv1\pmod4$ with the golden roots split, a golden root is a square if and only if $p$ splits completely in the splitting field of $x^4-x^2-1$, whose Galois group is dihedral of order 8, and complete splitting in a non-abelian field is not described by congruences. Whether that persists on the thin set of Pierpont primes is not known.

## 6. Two Uniqueness Theorems

**Theorem 6.1 (The base-6 relation).** T1, T2, T3 and T4 hold together only at $p=109$.

*Proof.* Suppose $p\equiv1\pmod4$ and $3\mid p-1$. By quadratic reciprocity $\left(\frac3p\right)=\left(\frac p3\right)=1$, so 3 is a square modulo $p$. For $6$ to be primitive it must be a non-square, so 2 is a non-square, which means $p\equiv5\pmod8$ and $a=2$. Then $p=4\cdot3^b+1$, $j=\max(2,b)$ and $c=6^j/(p-1)=2^{j-2}3^{j-b}$. For $b\ge2$, $c=2^{b-2}$, and $c\le3$ forces $b\le3$. For $b=1$, $c=3$. So $p\in\\{13,37,109\\}$, and the golden roots do not exist at 13 or 37, which are not $\pm1$ modulo 5. $\square$

At other members of the structural family the relation $6^j=2(p-1)$ holds as it does at 109, for example at 3889, 139969, 839809 and 5038849, and so $6^j\equiv-2\pmod p$ there, but 6 is not primitive. The relation is shared; the primitivity of 6 is unique to 109. The search confirms the first step: the only Pierpont primes below $10^{60}$ with 6 primitive are 13, 109 and 2917, all with $a=2$, and 2917 has $c=16$.

**Theorem 6.2 (The tame kernel).** $\lvert K_2(\mathcal O_{\mathbb Q(\sqrt p)})\rvert=p-1$ holds for three primes only, $5$, $109$ and $197$. Among them only $109$ is golden split, with two distinct golden roots in $\mathbb F_p$.

*Proof.* Let $K=\mathbb Q(\sqrt p)$ with discriminant $D$ and quadratic character $\chi$. The Birch–Tate formula, a theorem for real abelian fields, gives $\lvert K_2(\mathcal O_K)\rvert=w_2(K)\\,\zeta_K(-1)=(w_2/24)\\,B_{2,\chi}$, with $B_{2,\chi}=D^{-1}\sum_{a=1}^{D}\chi(a)a^2$, $w_2=24$ for $p\notin\\{2,5\\}$, $w_2(\mathbb Q(\sqrt5))=120$ and $w_2(\mathbb Q(\sqrt2))=48$. The functional equation gives $B_{2,\chi}=D^{3/2}L(2,\chi)/\pi^2$, and the Euler product gives $L(2,\chi)\ge\prod_q(1+q^{-2})^{-1}=\zeta(4)/\zeta(2)=\pi^2/15$. So $\lvert K_2\rvert\ge D^{3/2}/15$. For $p\equiv1\pmod4$, $D=p$ and $p^{3/2}/15\gt p-1$ once $p\ge225$, and the exact values below 225 leave 5, 109 and 197. For $p=2$ and $p\equiv3\pmod4$, $D\in\\{8,4p\\}$ and $D^{3/2}/15\gt p-1$ for every $p$. Of 5, 109 and 197, only $109\equiv-1\pmod5$; $5$ ramifies and $197\equiv2\pmod5$. $\square$

| $p$ | 2 | 3 | 5 | 7 | 13 | 29 | 41 | 61 | 101 | **109** | 113 | 149 | **197** | 241 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\lvert K_2\rvert$ | 4 | 4 | 4 | 16 | 4 | 12 | 32 | 44 | 76 | **108** | 144 | 140 | **196** | 568 |
| $p-1$ | 1 | 2 | 4 | 6 | 12 | 28 | 40 | 60 | 100 | **108** | 112 | 148 | **196** | 240 |

The script checks the bound numerically: $B_{2,\chi}=D^{3/2}L(2,\chi)/\pi^2$ matches to four decimals at eight primes, and the smallest observed $B_{2,\chi}/D^{3/2}$ is 0.0674 for $p\equiv1\pmod4$ and 0.0841 otherwise, both above $1/15\approx0.0667$.

**What the two theorems mean.** T4 amounts to $109=6^3/2+1$ with 6 primitive. T5 says the unit group of $\mathbb F_{109}$ and the tame kernel of $\mathbb Q(\sqrt{109})$, groups of different shape, have the same size, which can only happen at small primes because the kernel grows like $p^{3/2}$. Both traits entered the criterion because they were noticed at 109, and any trait taken from a single example tends to make that example unique. The content of this section is the two proofs and the fact that 109 is the smallest member of the structural family, not uniqueness as such.

## 7. Facts About 109 That Are Not Traits

Several observations made at 109 turn out to hold at every prime or to follow from the traits, so they do not distinguish it.

- *The cyclotomic orbit.* The 36 roots of $\Phi_{108}$ modulo 109 are the 36 primitive roots of $\mathbb F_{109}$. With conductor $p-1$ in place of 108 this holds at every prime, since the roots of $\Phi_{p-1}$ in $\mathbb F_p$ are by definition the elements of order $p-1$; the search checks it at all 77 primes below 400. With the conductor fixed at 108 it holds only when $q-1=108$.
- *One cyclic orbit for the golden root and the radix.* $11\equiv6^{83}\pmod{109}$ places a golden root in the cyclic orbit of 6. This holds at every prime where 6 is primitive, so it is covered by T4.
- *Generation.* The two golden reductions of the binary icosahedral group generate $\mathrm{SL}_ 2(\mathbb Z/109^e)$ for every $e$ (*Golden-clock fidelity and* $\mathrm{SL}_ 2$ *generation at 109*, Theorem 5.9). By Serre's lifting lemma this reduces to generation modulo $p$, which the proof note checks also at $p=29,41,61,89,101$ (§5.5). Only the explicit unipotent witness of trace 2 is particular to 109.
- *Blind censuses.* A rarity-weighted census of 79 frozen arithmetic properties ranked 109 fifteenth of 664,576 primes, behind 37 and 73 under every score (why 109 keeps turning up), and a panel of 17 physical-style tests singled it out in none (depth five and beyond). 109 wins only on scores built from the arithmetic the criterion already names, which is what a confluence of chosen traits predicts and what a distinguished prime would not.

## 8. Gaussian Shells under Trait T1

T1 says that $p\equiv1\pmod4$, which is the condition that $p$ splits in the Gaussian integers $\mathbb Z[i]$. This section collects what that one trait provides by itself: a factorization $p=\varpi\bar\varpi$, a quartic character and a Jacobi sum $\mathcal J_\chi$ attached to it, and for every $\ell$ a set of $4(\ell+1)$ Gaussian integers of norm $p^\ell$ whose behaviour under sampling along cyclic lines is governed by $p$-adic valuations. The statements are classical and elementary, and none of the theorems of the main paper uses them. They are included because the prime 109 is $3^2+10^2$ and the data below are the first things one meets at 109 once T1 is granted. The standard references are Ireland and Rosen (1990), Chapter 1 for $\mathbb Z[i]$, Chapter 8 for Gauss and Jacobi sums, and Chapter 18 for the curves $y^2=x^3-Dx$. Throughout, $\bar z$ is complex conjugation on $\mathbb Z[i]$, $N(z)=z\bar z$, and the units are $\\{\pm1,\pm i\\}$.

**Lemma 8.1 (Splitting).** Let $p$ be an odd prime. (a) If $p\equiv1\pmod4$, then $p=\varpi\bar\varpi$ for a prime $\varpi=a+bi$ of $\mathbb Z[i]$ with $N(\varpi)=p=a^2+b^2$, and $\varpi$ and $\bar\varpi$ are not associate. (b) If $p\equiv3\pmod4$, then $p$ is prime in $\mathbb Z[i]$, and $m^2+n^2=p^\ell$ has solutions only for even $\ell$, namely the four points $m+ni=u\\,p^{\ell/2}$ with $u$ a unit.

*Proof.* $\mathbb Z[i]$ is Euclidean for $N$, hence a unique factorization domain. (a) The group $\mathbb F_p^\times$ is cyclic of order divisible by 4, so there is an integer $\iota_0$ with $\iota_0^2\equiv-1\pmod p$. Then $p\mid(\iota_0+i)(\iota_0-i)=\iota_0^2+1$, but $p$ divides neither factor in $\mathbb Z[i]$, since the quotient by $p$ has imaginary part $\pm1/p$. So $p$ is not prime, and $p=\alpha\beta$ with neither factor a unit. From $p^2=N(\alpha)N(\beta)$ we get $N(\alpha)=p$. An element whose norm is a rational prime is prime, since a proper factorization would contain a factor of norm 1. Put $\varpi=\alpha$; then $\bar\varpi$ is also prime and $\varpi\bar\varpi=p$. If $\bar\varpi=uJ$ for a unit $u$, then $u=1$ gives $b=0$, $u=-1$ gives $a=0$, and $u=\pm i$ gives $a=\pm b$, so $p=2a^2$. None of these is possible for an odd prime. (b) If $p=\alpha\beta$ with non-units, then $N(\alpha)=p=a^2+b^2$, which is impossible because squares are $0$ or $1$ modulo 4. So $p$ is prime, the only prime factor of $m+ni$ when its norm is $p^\ell$, and $m+ni=u\\,p^j$ with $2j=\ell$. $\square$

**Theorem 8.2 (The shell).** Let $p\equiv1\pmod4$ with $p=\varpi\bar\varpi$ as in Lemma 8.1. For $\ell\ge0$, the integer solutions of $m^2+n^2=p^\ell$ are exactly

$$
m+ni=u\\,\varpi^a\bar\varpi^{\\,\ell-a},\qquad u\in\\{1,-1,i,-i\\},\quad 0\le a\le \ell,
$$

and these $4(\ell+1)$ Gaussian integers are pairwise distinct.

*Proof.* Put $z=m+ni$, so $N(z)=p^\ell$. Every prime factor of $z$ divides $z\bar z=p^\ell$, hence divides $p=\varpi\bar\varpi$, hence is associate to $\varpi$ or to $\bar\varpi$. So $z=u\varpi^a\bar\varpi^{\\,b}$ with $N(z)=p^{a+b}$, which forces $a+b=\ell$. Conversely each such element has norm $p^\ell$. Since $\varpi$ and $\bar\varpi$ are non-associate primes, unique factorization determines $u$, $a$ and $b$ from $z$. $\square$

At 109, take $\varpi=3+10i$. For $\ell=1$ the eight points are $(\pm3,\pm10)$ and $(\pm10,\pm3)$. For $\ell=2$ there are twelve: $u\varpi^2$ with $\varpi^2=-91+60i$, $u\bar\varpi^2$, and $u\\,109$, which are the points $(\pm91,\pm60)$, $(\pm60,\pm91)$, $(\pm109,0)$ and $(0,\pm109)$. At the prime $p=107\equiv3\pmod4$ the shells are empty for odd $\ell$ and have four points for even $\ell$, by Lemma 8.1(b).

**Evaluation maps.** Let $\mathbb Z_ p$ be the $p$-adic integers and $v$ the $p$-adic valuation. Since $X^2+1$ has the simple roots $\pm\iota_ 0$ modulo $p$, Hensel's lemma gives exactly two roots $\pm\iota\in\mathbb Z_ p$. Each gives a ring homomorphism $\mathrm{ev}_ {\pm\iota}\colon\mathbb Z[i]\to\mathbb Z_ p$, $i\mapsto\pm\iota$, and $\mathrm{ev}_ {-\iota}(z)=\mathrm{ev}_ \iota(\bar z)$.

**Lemma 8.3 (Adapted root).** Exactly one of $\mathrm{ev}_ {\iota}$, $\mathrm{ev}_ {-\iota}$ sends $\varpi$ into $p\mathbb Z_ p$. For that map $\mathrm{ev}$ we have $v(\mathrm{ev}(\varpi))=1$, $\mathrm{ev}(\bar\varpi)$ is a unit, and for $z=u\varpi^a\bar\varpi^{\\,\ell-a}$ we have $v(\mathrm{ev}(z))=a$. The four values $\mathrm{ev}(u)$ are units, pairwise incongruent modulo $p$.

*Proof.* We have $\mathrm{ev}_ \iota(\varpi)\mathrm{ev}_ \iota(\bar\varpi)=p$, so exactly one of the two factors has valuation 1 and the other is a unit. Since $\mathrm{ev}_ {-\iota}(\varpi)=\mathrm{ev}_ \iota(\bar\varpi)$, exactly one of $\mathrm{ev}_ {\pm\iota}$ sends $\varpi$ to valuation 1, and we call it $\mathrm{ev}$. Then $v(\mathrm{ev}(z))=a\cdot1+(\ell-a)\cdot0$. The values $\mathrm{ev}(u)\in\\{\pm1,\pm\iota\\}$ are pairwise incongruent modulo $p$ because $p$ is odd and $\iota^2=-1$, so $\iota\not\equiv\pm1$. $\square$

**Theorem 8.4 (Ranks along one line and two lines).** Let $S_\ell$ be the set of $4(\ell+1)$ points of Theorem 8.2, let $e\ge1$, and let $\iota_e\in\mathbb Z$ represent $\mathrm{ev}(i)$ modulo $p^e$. For $c\in\mathbb C^{S_\ell}$ put $f_c(q)=\sum_{s\in S_\ell}c_s\\,e^{2\pi i\\,s\cdot q}$ on $\mathbb R^2/\mathbb Z^2$, and consider the two cyclic lines $q_j=j(1,\iota_e)/p^e$ and $q_j'=j(1,-\iota_e)/p^e$, for $j\in\mathbb Z/p^e$. Let $K_e$ be the space of $c$ with $f_c(q_j)=0$ for all $j$, and $K_e'$ the space with $f_c(q_j)=f_c(q'_j)=0$ for all $j$. Then

$$
\dim K_e=\max\\{4\max(\ell-e+1,0)-1,\\,0\\},\qquad
\dim K_e'=\max\\{4\max(\ell-2e+1,0)-1,\\,0\\}.
$$

The rank of the sampling map is $4(\ell+1)$ minus the dimension. In particular one line resolves the whole shell if and only if $e\ge \ell+1$, and two lines do so if and only if $2e\ge \ell+1$.

*Proof.* For $s=(m,n)$ identified with $z=m+ni$ we have $s\cdot q_ j=j(m+n\iota_ e)/p^e$, so $f_ c(q_ j)=\sum_ rT(c)_ r\\,e^{2\pi i\\,rj/p^e}$ where $T(c)_ r=\sum_ {s:\\,\beta(s)=r}c_ s$ (we call a point $s\in S_ \ell$ a mode of $f_ c$, and the residue $r$ its frequency bin) and $\beta(z)=\mathrm{ev}(z)\bmod p^e$. The discrete Fourier transform on $\mathbb Z/p^e$ is invertible, so $K_ e=\ker T$. Write $z=u\varpi^a\bar\varpi^{\\,\ell-a}$. By Lemma 8.3, if $a\ge e$ then $\beta(z)=0$. If $a\lt e$, then $\beta(z)\ne0$, and two such modes with the same $\beta$ have the same $a$, because $v(\mathrm{ev}(z))=a$ is determined by the class modulo $p^e$. Then $\mathrm{ev}(u)w\equiv\mathrm{ev}(u')w\pmod{p^e}$ with $w=\mathrm{ev}(\varpi)^a\mathrm{ev}(\bar\varpi)^{\ell-a}$ of valuation $a\lt e$, so $\mathrm{ev}(u)\equiv\mathrm{ev}(u')\pmod p$ and $u=u'$. Thus each mode with $a\lt e$ has its own frequency bin, and all $4\max(\ell-e+1,0)$ modes with $a\ge e$ share the bin 0. Hence $\ker T=\\{c:\ c_ s=0\text{ for }a\lt e,\ \sum_ {a\ge e}c_ s=0\\}$, of dimension $\max(m_ 0-1,0)$ with $m_ 0=4\max(\ell-e+1,0)$.

For the second line, $\mathrm{ev}_ {-\iota}(z)=\mathrm{ev}(\bar z)$ and $\bar z=\bar u\varpi^{\\,\ell-a}\bar\varpi^{\\,a}$, so the same argument applies with $a$ replaced by $\ell-a$ and $u$ by $\bar u$. The kernel of the second sampling map is $\\{c:\ c_ s=0\text{ for }\ell-a\lt e,\ \sum_ {\ell-a\ge e}c_ s=0\\}$. Both conditions together force $c_ s=0$ unless $e\le a\le \ell-e$. For the remaining $m=4\max(\ell-2e+1,0)$ modes the two sum conditions coincide, since the other coefficients vanish. So $\dim K_ e'=\max(m-1,0)$. The kernel dimension vanishes if and only if $m_ 0\le1$, that is $m_ 0=0$, which is $e\ge \ell+1$, and similarly $m=0$ if and only if $2e\ge \ell+1$. $\square$

At 109 with $\ell=2$ (twelve modes) the ranks are $5,9,12$ for one line at $e=1,2,3$, and $9,12,12$ for two lines. The second line saves one level of precision here, and in general it roughly halves the precision needed, from $e\ge \ell+1$ to $e\ge(\ell+1)/2$.

**The quartic character and its Jacobi sum.** Let $g$ be a primitive root modulo $p\equiv1\pmod4$, and define $\chi(g^s)=i^s$ on $\mathbb F_p^\times$ and $\chi(0)=0$. Then $\chi$ has order 4 and takes values in $\mathbb Z[i]$. Its square $\eta=\chi^2$ is the Legendre symbol, with $\eta(-1)=1$, and $\bar\chi=\chi^{-1}=\chi^3$. Put $\mathcal J_\chi=\sum_{u\in\mathbb F_p}\chi(u)\chi(1-u)\in\mathbb Z[i]$ and $\mathcal J(\chi,\eta)=\sum_u\chi(u)\eta(1-u)$.

**Lemma 8.5 (The Jacobi sum).** (a) $\mathcal J_ \chi\bar{\mathcal J}_ \chi=p$, so $\mathcal J_ \chi$ is a Gaussian prime of norm $p$. (b) Under the map $\overline{\mathrm{ev}}\colon\mathbb Z[i]\to\mathbb F_ p$, $i\mapsto g^{(p-1)/4}$, we have $\overline{\mathrm{ev}}(\mathcal J_ \chi)=0$. So the adapted root of Lemma 8.3 for $\varpi=\mathcal J_ \chi$ satisfies $\iota\equiv g^{(p-1)/4}\pmod p$. (c) $\mathcal J(\chi,\eta)=\eta(2)\mathcal J_ \chi$.

*Proof.* (a) Let $\zeta=e^{2\pi i/p}$ and $G(\psi)=\sum_x\psi(x)\zeta^x$ for a nontrivial character $\psi$. First, $|G(\psi)|^2=p$: writing $x=ty$,

$$
G(\psi)\overline{G(\psi)}=\sum_{t\ne0}\psi(t)\sum_{y\ne0}\zeta^{y(t-1)}=(p-1)-\sum_{t\ne0,1}\psi(t)=(p-1)+1=p,
$$

because $\sum_{t\ne0,1}\psi(t)=-\psi(1)=-1$.
Second, if $\psi_1\psi_2$ is nontrivial then $G(\psi_1)G(\psi_2)=\mathcal J(\psi_1,\psi_2)\\,G(\psi_1\psi_2)$: group the terms of $\sum_{x,y}\psi_1(x)\psi_2(y)\zeta^{x+y}$ by $s=x+y$. For $s\ne0$ write $x=su$, $y=s(1-u)$, which gives $\psi_1\psi_2(s)\zeta^s\psi_1(u)\psi_2(1-u)$. For $s=0$ the terms sum to $\psi_2(-1)\sum_x\psi_1\psi_2(x)=0$. Applying this with $\psi_1=\psi_2=\chi$ gives $G(\chi)^2=\mathcal J_\chi G(\eta)$, so $|\mathcal J_\chi|^2=p^2/p=p$.

(b) Let $n=(p-1)/4\ge1$ and $\iota=g^n\in\mathbb F_p$. For $u=g^s$ we have $\chi(u)=i^s$ and $u^n=\iota^s$, and also $\chi(0)=0=0^n$, so $\overline{\mathrm{ev}}(\chi(u))=u^n$ for all $u$. Hence $\overline{\mathrm{ev}}(\mathcal J_\chi)=\sum_{u\in\mathbb F_p}u^n(1-u)^n=\sum_{j=0}^n(-1)^j\binom nj\sum_uu^{n+j}$. For an integer $r$ with $0\lt r\lt p-1$ we have $\sum_{u\in\mathbb F_p}u^r=0$, and here $n\le n+j\le2n=(p-1)/2$. So the sum vanishes.

(c) Since $\eta(1-u)=\\#\\{t:t^2=1-u\\}-1$, we get $\mathcal J(\chi,\eta)=\sum_t\chi(1-t^2)-\sum_u\chi(u)=\sum_t\chi(1-t^2)$. Put $t=1-2z$. Then $1-t^2=(1-t)(1+t)=4z(1-z)$, and $\chi(4)=\chi(2)^2=\eta(2)$, so the sum equals $\eta(2)\sum_z\chi(z)\chi(1-z)=\eta(2)\mathcal J_\chi$. $\square$

Part (a) is Ireland and Rosen, Chapter 8, and it gives another proof that $p$ is a sum of two squares for $p\equiv1\pmod4$. The Jacobi sum is a particular associate of $\varpi$ or $\bar\varpi$ fixed by the choice of $\chi$, and it is classical (Ireland and Rosen, Chapter 9) that $-\chi(-1)\mathcal J_\chi$ is the primary associate, congruent to $1$ modulo $2+2i$.

**Theorem 8.6 (A character sum with Gaussian value).** For $p\equiv1\pmod4$,

$$
\sum_{x\in\mathbb F_p}\eta(x^3-9x)=2\\,\eta(6)\operatorname{Re}\mathcal J_\chi .
$$

Equivalently, the curve $E\colon y^2=x^3-9x$ has $\\#E(\mathbb F_p)=p+1+2\eta(6)\operatorname{Re}\mathcal J_\chi$ points including the point at infinity, and its Frobenius trace is $a_p=p+1-\\#E(\mathbb F_p)=-2\eta(6)\operatorname{Re}\mathcal J_\chi$, with $a_p^2-4p=-4(\operatorname{Im}\mathcal J_\chi)^2$.

*Proof.* Since $p\ge5$, substitute $x=3z$: $x^3-9x=27z(z^2-1)$ and $\eta(27)=\eta(3)$. Because $\eta(-1)=1$, the sum is $\eta(3)\sum_z\eta(z)\eta(1-z^2)$, and the term $z=0$ vanishes. For $z\ne0$ put $w=z^2$. Then $\eta(z)=\chi(z)^2=\chi(w)$, and each nonzero $w$ has $1+\eta(w)$ square roots $z$. So

$$
\sum_z\eta(z)\eta(1-z^2)=\sum_{w\ne0}(1+\eta(w))\chi(w)\eta(1-w)=\mathcal J(\chi,\eta)+\mathcal J(\bar\chi,\eta),
$$

using $\eta\chi=\chi^3=\bar\chi$. As $\eta$ is real, $\mathcal J(\bar\chi,\eta)=\overline{\mathcal J(\chi,\eta)}$, so the sum is $2\operatorname{Re}\mathcal J(\chi,\eta)=2\eta(2)\operatorname{Re}\mathcal J_\chi$ by Lemma 8.5(c). Multiplying by $\eta(3)$ gives the formula. The point count is $1+\sum_x(1+\eta(x^3-9x))$, and the last claim is $a_p^2-4p=4(\operatorname{Re}\mathcal J_\chi)^2-4\mathcal J_\chi\bar{\mathcal J}_\chi$. $\square$

**Corollary 8.7 (Overlap of two character functions).** Let $u,v\in\mathbb C^{\mathbb F_p}$ be $u(a)=\chi(a)/\sqrt{p-1}$ and $v(a)=\overline{\chi(1-a)}/\sqrt{p-1}$. They are unit vectors, and $\langle v,u\rangle=\sum_a\overline{v(a)}u(a)=\mathcal J_\chi/(p-1)$, so $|\langle v,u\rangle|=\sqrt p/(p-1)$.

*Proof.* $\sum_a|\chi(a)|^2=p-1$, and likewise for $v$, since $\chi$ vanishes only at 0 and $\chi(1-a)$ only at $a=1$. The inner product is $(p-1)^{-1}\sum_a\chi(1-a)\chi(a)=\mathcal J_\chi/(p-1)$, and $|\mathcal J_\chi|=\sqrt p$ by Lemma 8.5(a). $\square$

**The numbers at 109.** Take $g=11$, a golden root, so $\chi(11)=i$. Direct summation gives $\mathcal J_ \chi=3+10i$, with $3^2+10^2=109$. The prime $109\equiv5\pmod8$ has $\eta(2)=-1$, and $\eta(3)=\left(\tfrac{109}3\right)=1$, so $\eta(6)=-1$. Theorem 8.6 gives $a_ {109}=-2(-1)(3)=6$, so $\\#E(\mathbb F_ {109})=104$ and $X^2-6X+109=(X-\mathcal J_ \chi)(X-\bar{\mathcal J}_ \chi)$. The element $g^{27}=11^{27}\equiv76\pmod{109}$ is the root in Lemma 8.5(b): $3+10\cdot76=763=7\cdot109$. Under the opposite root $i\mapsto33=-76$ the Jacobi sum goes to $3+330\equiv6$ and its conjugate to $3-330\equiv0$. The overlap in Corollary 8.7 has modulus $\sqrt{109}/108\approx0.0967$. The value $a_ {109}=6$ equals the base-6 radix of T4. We have no explanation for this and nothing relies on it. The script [gaussian_shell_check.py](verification/gaussian_shell_check.py) checks every statement of this section, by brute-force enumeration of shells, by incidence and Fourier sampling matrices for the ranks, and by point counts, at $p=5,13,29$ and $109$.

## 9. Alignment With the Cyclotomic Companion's Census

The cyclotomic material in this repository ([EXTENSION_SUMMARY §3](https://github.com/JHollenb/linearization-boundary/blob/master/cyclotomic/EXTENSION_SUMMARY.md#3-confluence-prime-enumeration), [exp12 script](https://github.com/JHollenb/linearization-boundary/blob/master/cyclotomic/exp12_confluence_prime_search.py)) runs a census of the same three traits with $b\ge0$, finds seven members below $10^7$ and fourteen Pierpont members below $10^{15}$, and reports 109 as the least. By Lemma 3.2 the choice $b\ge0$ adds nothing, and [confluence_clock_data.py](verification/confluence_clock_data.py) confirms that our family has the same fourteen members below $10^{15}$.

Its fourth trait is different from T4: $(p-1)\mid B^3$ and $B^3\equiv-2\pmod p$ for an integer $1\le B\le20$, with the only hit $(109,6)$. The bound $B\le20$ caps $p$ at 8001 and is what makes the hit unique. Without it the condition is weak. By the Chinese remainder theorem a suitable $B$ exists if and only if $-2$ is a cube modulo $p$, which holds at 103 of the 148 family members below $10^{150}$. The exact relation $B^3=2(p-1)$, the natural unbounded analogue of $6^3=2\cdot108$, holds at 22 of them, among them $5038849=216^3/2+1$ and $57395629=486^3/2+1$. T4 replaces the size bound by a structural condition, that 6 itself is primitive, and Theorem 6.1 then proves uniqueness for every prime. We recommend that the companion's census cite Theorem 6.1 instead of the bounded search, or state that the bound on $B$ is what makes 109 unique.

## 10. Literature

- *Lemma 3.1 is Shanks's.* A Fibonacci primitive root is a primitive root $g$ with $g^2\equiv g+1$. Shanks (1972, §2) shows that for $p\equiv1\pmod4$ the two golden roots are both primitive or neither is, and his Table 1 lists $109$ with roots $11$ and $99$. The primes with a Fibonacci primitive root are OEIS A003147, and 109 is among them. Their density is conjectured by Shanks to be $27A/38\approx0.2657$ of all primes, with $A$ Artin's constant, and this was proved under the generalized Riemann hypothesis by Lenstra (1977) and by Sander (1990); see Moree's survey of Artin's conjecture, §24.
- *Pierpont primes.* Primes of the form $2^a3^b+1$ are OEIS A005109. That there are infinitely many is conjectured and open; see Gleason (1988). So the infinitude of the structural family cannot be settled with current methods.
- *The tame kernel.* The Birch–Tate formula for real abelian fields follows from the main conjecture of Iwasawa theory (Mazur and Wiles 1984; Wiles 1990) for the odd part, and from Kolster's appendix to Rognes and Weibel (2000) for the 2-part. Lim and Qin (2025, Table 1) tabulate $\lvert K_2(\mathcal O_K)\rvert$ for real quadratic fields of discriminant at most 501, and their table gives $108=2^2\cdot3^3$ at $D=109$; a scan of it finds $\lvert K_2\rvert=D-1$ among primes $D\equiv1\pmod4$ only at 5, 109 and 197, as in Theorem 6.2. We did not find the statement that these are the only primes with $\lvert K_2\rvert=p-1$.
- *Gaussian integers and Jacobi sums.* Section 8 is classical. The splitting of primes $p\equiv1\pmod4$ in $\mathbb Z[i]$, the count $4(\ell+1)$ of representations of $p^\ell$ as a sum of two squares, and the evaluation of $|\mathcal J_\chi|^2=p$ through Gauss sums are in Ireland and Rosen (1990), Chapters 1 and 8, and the point count of $y^2=x^3-Dx$ by a quartic Jacobi sum is treated in Ireland and Rosen, Chapter 18, §4 (the local case). Theorem 8.4 is an elementary valuation count, and in lattice language it is aliasing for a rank-1 lattice rule: the points $q_j$ form the lattice generated by $(1,\iota_e)/p^e$, and the kernel $K_e$ is the space of coefficient vectors supported on frequencies in its dual lattice $\\{s:\ s\cdot(1,\iota_e)\equiv0\pmod{p^e}\\}$ (Sloan and Joe 1994). We did not find a published statement of it, so it may be folklore.
- *Wall–Sun–Sun primes.* The threshold $k_p$ exceeds 1 if and only if $p$ is a Wall–Sun–Sun prime (Wall 1960; Sun and Sun 1992), and none is known.
- *The name and the family.* OEIS has no entry for "confluence prime" and no sequence beginning 109, 3889, 10369, and a web search found the word "confluence" only in the sense of rewriting systems. So the family appears not to be listed and the name does not clash. The literature check also computed the family independently below $10^{18}$ and found 17 members beginning with the eight listed in Section 5.

References: D. Shanks, "Fibonacci primitive roots", *Fibonacci Quart.* 10 (1972) 163–168, 181; D. Shanks, L. Taylor, "An observation of Fibonacci primitive roots", *Fibonacci Quart.* 11 (1973) 159–160; H. W. Lenstra Jr., "On Artin's conjecture and Euclid's algorithm in global fields", *Invent. Math.* 42 (1977) 201–224; P. Moree, "Artin's primitive root conjecture — a survey", arXiv:math/0412262; A. M. Gleason, "Angle trisection, the heptagon, and the triskaidecagon", *Amer. Math. Monthly* 95 (1988) 185–194; B. Mazur, A. Wiles, "Class fields of abelian extensions of $\mathbb Q$", *Invent. Math.* 76 (1984) 179–330; A. Wiles, "The Iwasawa conjecture for totally real fields", *Ann. of Math.* 131 (1990) 493–540; J. Rognes, C. Weibel, "Two-primary algebraic $K$-theory of rings of integers in number fields", with an appendix by M. Kolster, *J. Amer. Math. Soc.* 13 (2000) 1–54; M. F. Lim, C. Qin, "On even $K$-groups of rings of integers of real abelian fields", arXiv:2509.13796; D. D. Wall, "Fibonacci series modulo $m$", *Amer. Math. Monthly* 67 (1960) 525–532; K. Ireland, M. Rosen, *A Classical Introduction to Modern Number Theory*, 2nd ed., Springer, 1990; I. H. Sloan, S. Joe, *Lattice Methods for Multiple Integration*, Oxford University Press, 1994; Z.-H. Sun, Z.-W. Sun, "Fibonacci numbers and Fermat's last theorem", *Acta Arith.* 60 (1992) 371–388; OEIS A003147 and A005109.

## 11. Verification

| Script | What it checks | Runtime |
|---|---|---|
| [confluence_prime_search.py](verification/confluence_prime_search.py) | Section 5 counts below $10^6$ and the Pierpont list below $10^{60}$; the tame kernel by Birch–Tate and the bound of Theorem 6.2; the case analysis of Theorem 6.1; the orbit facts of Section 7 | 58.6 s |
| [confluence_family_growth.py](verification/confluence_family_growth.py) | the growth table below $10^{150}$ and Lucas certificates for all 148 members | 19.9 s |
| [confluence_clock_data.py](verification/confluence_clock_data.py) | the golden-matrix table of Section 5, the alignment of Section 9, and the golden trace data quoted in the main paper | 0.4 s (55 checks) |
| [gaussian_shell_check.py](verification/gaussian_shell_check.py) | Section 8 at $p=5,13,29,109$: shells by brute force for $\ell\le4$, the rank formulas of Theorem 8.4 on incidence and Fourier sampling matrices, the Jacobi-sum identities and the point counts of Theorem 8.6, and the numbers at 109 | under 1 s |

Each script uses exact integer arithmetic with `sympy`, writes a JSON file to `verification/results/`, and is run from `verification/`. The runtimes are from one sequential run on 2026-11-30 on an Apple M3 Pro laptop with Python 3.10.14 and sympy 1.14.0, and every check passed. `confluence_clock_data.py` reads the JSON file written by `confluence_family_growth.py`, so it runs last. `gaussian_shell_check.py` is independent of the other three, uses `numpy` and `sympy`, and writes no file.

## 12. What This Note Does Not Establish

- **That the structural family is infinite.** It lies inside the Pierpont primes, whose infinitude is open, so a proof would settle that question. The measured statement is that the family is a steady fraction, about one in eight, of the Pierpont primes up to $10^{150}$.
- **That these are the right traits.** The criterion is a choice. Dropping T3 makes 41 the smallest prime with T1 and T2. The search answers which primes meet these traits, not which traits matter.
- **Anything about the Birch–Tate formula itself.** Theorem 6.2 depends on it and cites it.
- **That 109 is needed for any theorem in the main paper.** It is not.
