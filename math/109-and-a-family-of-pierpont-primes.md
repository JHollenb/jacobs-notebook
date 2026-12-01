# The prime 109 and a family of Pierpont primes with Fibonacci primitive roots

## Abstract

Call a prime $p$ a member of the *structural family* if (T1) $p\equiv1\pmod4$, (T2) both roots of $X^2-X-1$ modulo $p$ exist and are primitive roots, and (T3) $p-1=2^a3^b$ with $a\ge2$, $b\ge1$. We prove that $109$ is the smallest member, and that for every member the cat map $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$ has period exactly $(p-1)/2$ modulo $p$, an even number, with $C^{(p-1)/4}\equiv-I\pmod p$. We then prove two uniqueness statements that hold for all primes. First, adding the condition (T4) that $6$ is a primitive root with $6^{\max(a,b)}=c\,(p-1)$ for some integer $c\le3$ leaves only $p=109$, where $6^3=2\cdot108$. Second, adding the condition (T5) $|K_2(\mathcal O_{\mathbb Q(\sqrt p)})|=p-1$ also leaves only $109$. Both added conditions were read off from $109$, so these uniqueness statements are coincidences made precise rather than evidence that $109$ is distinguished; the mathematical content is the proofs and the fact that $109$ is the least member of the family. The family continues $3889, 10369, 139969, 839809, 1179649, 5038849,\dots$ (51 members below $10^{60}$, computed). It is contained in the Pierpont primes, so its infinitude would imply that there are infinitely many Pierpont primes, which is open.

## Problem

The prime $109$ recurs as a convenient example in work on the cat map modulo prime powers (see [the return-fidelity note](return-fidelity-for-sl2-clocks-modulo-prime-powers.md)): there $C$ has the longest possible split period $(p-1)/2$, the period is even so that $-I$ is a power of $C$, and all periods of split elements have only the prime factors 2 and 3. The question is which primes share these properties, where $109$ sits among them, and in what precise sense, if any, it is singled out.

## Main result

Let $p$ be an odd prime. The *golden roots* are the roots of $X^2-X-1$ in $\mathbb F_p$. A *Pierpont prime* is a prime of the form $2^a3^b+1$.

| Trait | Condition on $p$ | At $109$ |
|---|---|---|
| T1 | $p\equiv1\pmod4$ | $109=4\cdot27+1$ |
| T2 | $p\equiv\pm1\pmod5$ and both golden roots are primitive roots modulo $p$ | roots $11$ and $99$, both of order $108$ |
| T3 | $p-1=2^a3^b$ with $a\ge2$, $b\ge1$ | $108=2^2\cdot3^3$ |
| T4 | T3 holds, $6$ is a primitive root modulo $p$, and $6^j=c\,(p-1)$ with $j=\max(a,b)$ and $c\in\{1,2,3\}$ | $6^3=216=2\cdot108$ |
| T5 | $\lvert K_2(\mathcal O_{\mathbb Q(\sqrt p)})\rvert=p-1$ | $\lvert K_2\rvert=108$ |

The *structural family* is the set of primes with T1, T2 and T3.

**Theorem 1.** $109$ is the smallest member of the structural family.

**Theorem 2.** For every member $p$ of the structural family, $C\bmod p$ is diagonalizable over $\mathbb F_p$ with order $h_p=(p-1)/2$, which is even, and $C^{(p-1)/4}\equiv-I\pmod p$. If moreover $k_p:=v_p(C^{h_p}-I)=1$ (which holds unless $p$ is a Wall–Sun–Sun prime), then $C$ has order $\tfrac{p-1}2p^{e-1}$ modulo $p^e$ and $C^{\frac{p-1}4p^{e-1}}\equiv-I\pmod{p^e}$ for every $e\ge1$. At $p=109$: $C^{27\cdot109^{e-1}}\equiv-I\pmod{109^e}$.

**Theorem 3 (the base-6 relation).** T1, T2, T3 and T4 hold together only for $p=109$.

**Theorem 4 (the tame kernel).** T5 holds only for $p\in\{5,109,197\}$, and of these only $109$ has two distinct golden roots. In particular, $109$ is the only member of the structural family with T5.

**Remark (infinitude).** Every member is a Pierpont prime by T3, so if the structural family is infinite then there are infinitely many Pierpont primes. That is a well-known open problem.

## Setup and notation

$Q=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$, $C=Q^2$. $Q$ has characteristic polynomial $X^2-X-1$, so modulo $p\equiv\pm1\pmod5$ its eigenvalues are the golden roots $g$ and $-g^{-1}$ (their product is $-1$), and $C$ has eigenvalues $g^2$ and $g^{-2}$. A *Fibonacci primitive root* is a primitive root $g$ modulo $p$ with $g^2\equiv g+1$ [Sh72].

**Lemma 5 (Shanks).** Let $p\equiv\pm1\pmod5$ be prime and $g$ a golden root, so that the other is $-g^{-1}$. Both are primitive if and only if $g$ is primitive and $p\equiv1\pmod4$. Hence T2 implies T1, and T2 holds if and only if $p\equiv1\pmod4$ and $p$ has a Fibonacci primitive root.

*Proof.* Let $g$ be primitive. Then $-1=g^{(p-1)/2}$ and $-g^{-1}=g^{(p-3)/2}$, which is primitive iff $\gcd\bigl(\tfrac{p-3}2,p-1\bigr)=1$. Since $(p-1)-2\cdot\tfrac{p-3}2=2$, this gcd divides 2, and it is 1 iff $\tfrac{p-3}2$ is odd, i.e. $p\equiv1\pmod4$. If $g$ is not primitive, T2 fails. ∎

**Lemma 6 (golden roots on Pierpont primes).** Let $p=2^a3^b+1$ be prime with $b\ge1$. Then $p\not\equiv1\pmod5$, and the golden roots exist (are two distinct elements of $\mathbb F_p$) iff $a+3b\equiv3\pmod4$.

*Proof.* Modulo 5, $3\equiv2^3$ and $2$ has order 4, so $p\equiv2^{a+3b}+1$, which is $2,3,0,4$ for $a+3b\equiv0,1,2,3\pmod4$. The class $2$ gives $5\mid p$, impossible for $p=2^a3^b+1>5$. The roots exist iff $\left(\frac5p\right)=1$ iff $p\equiv\pm1\pmod5$, and only $p\equiv4$ occurs. ∎

**Lemma 7.** If $p-1=2^a3^b$ with $a,b\ge1$, then $g\in\mathbb F_p^\times$ is primitive iff it is neither a square nor a cube.

*Proof.* $g$ is primitive iff $g^{(p-1)/q}\ne1$ for each prime $q\mid p-1$, here $q\in\{2,3\}$, and $g^{(p-1)/q}=1$ iff $g$ is a $q$-th power (as $\mathbb F_p^\times$ is cyclic and $q\mid p-1$). ∎

## Proof

### Theorem 1

The primes $p<109$ with $p-1=2^a3^b$, $a\ge2$, $b\ge1$ come from $p-1\in\{12,24,36,48,72,96\}$, giving the primes $13,37,73,97$ ($25$ and $49$ are not prime). Their residues modulo 5 are $3,2,3,2$, so none has golden roots and none satisfies T2. At $109$: $108=2^2\cdot3^3$, $109\equiv1\pmod4$, $109\equiv4\pmod5$, and the golden roots are $11$ and $99$ ($11^2=121\equiv12=11+1$, and $11+99=110\equiv1$). By Lemma 7 it suffices that $11$ and $99$ are neither squares nor cubes modulo 109, i.e. $11^{54},99^{54}\not\equiv1$ and $11^{36},99^{36}\not\equiv1$, which is a direct computation (Checks; by Lemma 5 it is enough to do it for $11$). ∎

### Theorem 2

Let $g$ be a golden root; by T2 it is primitive, so $g^2$ has order $(p-1)/2$. As $p-1\ge108>4$, $g^4\ne1$, so the eigenvalues $g^2\ne g^{-2}$ of $C\bmod p$ are distinct and $C\bmod p$ is diagonalizable over $\mathbb F_p$ with order $\mathrm{ord}(g^2)=(p-1)/2$. This is even by T1. Then $C^{(p-1)/4}$ has eigenvalues $g^{\pm(p-1)/2}=-1$ and is diagonalizable, so it is $-I$ modulo $p$. The statements modulo $p^e$ are Theorems 1 and 2 of [the return-fidelity note](return-fidelity-for-sl2-clocks-modulo-prime-powers.md) with $h=(p-1)/2$ and $k=k_p$; there it is also shown that $k_p=v_p(F_{2h_p})$, which equals $1$ unless $p$ is a Wall–Sun–Sun prime [Wa60; SS92]. At $109$, $k_{109}=1$ is a direct computation (Checks of that note). ∎

### Theorem 3

Assume T1–T4. By T1 and $3\mid p-1$, quadratic reciprocity gives $\left(\frac3p\right)=\left(\frac p3\right)=1$, so $3$ is a square modulo $p$. A primitive root is a non-square, so T4 forces $6$, hence $2$, to be a non-square: $p\equiv\pm3\pmod8$, and with T1, $p\equiv5\pmod8$, so $a=2$. Then $p=4\cdot3^b+1$, $j=\max(2,b)$ and $c=6^j/(p-1)=2^{j-2}3^{j-b}$. For $b=1$: $c=3$, $p=13$. For $b\ge2$: $c=2^{b-2}\le3$ forces $b\in\{2,3\}$, $p\in\{37,109\}$. Neither $13$ nor $37$ is $\pm1$ modulo 5, so T2 fails there. At $109$, T1–T3 hold by Theorem 1, $6^3=2\cdot108$, and $6$ is primitive: by Lemma 7 it suffices that $6^{54}\equiv-1$ and $6^{36}\not\equiv1\pmod{109}$ (Checks). ∎

### Theorem 4

The first statement is the theorem of [the tame-kernel note](tame-kernels-of-order-p-minus-one.md), which rests on the Birch–Tate formula. Of $5,109,197$, only $109\equiv\pm1\pmod5$; $5$ gives the double root $X^2-X-1\equiv(X-3)^2$. By Theorem 1, $109$ is in the structural family. ∎

## Checks

The script [checks/109-and-a-family-of-pierpont-primes/check.py](checks/109-and-a-family-of-pierpont-primes/check.py) runs in about 3 s (Python 3.10, sympy for `isprime`, exact integers):

```
cd math/checks/109-and-a-family-of-pierpont-primes && python3 check.py
```

It checks Theorem 1 directly (the T3 primes below 110 are $13,37,73,97,109$ with residues $3,2,3,2,4$ modulo 5; $11,99$ are primitive modulo 109); lists all Pierpont primes $2^a3^b+1<10^{60}$ with $a\ge2$, $b\ge1$ (446 of them, by `sympy.isprime`); finds among them exactly 51 members of the structural family, each certified prime by a Lucas certificate (a golden root $g$ with $g^{p-1}\equiv1$ and $g^{(p-1)/2},g^{(p-1)/3}\not\equiv1$); finds T4 only at $13$ and $109$, and $6$ primitive only at $13,109,2917$; checks Lemma 6 on all 446 primes and Lemma 5 for all $p<20000$; and recomputes the case analysis of Theorem 3. The first members are
$$
109,\ 3889,\ 10369,\ 139969,\ 839809,\ 1179649,\ 5038849,\ 57395629,\ 10871635969,\ 77309411329,
$$
with 32 members below $10^{30}$ and 51 below $10^{60}$. These counts are measurements, not theorems; the list of Pierpont primes relies on `sympy.isprime` for the non-members.

## Scope and remarks

**How much is selection.** T1–T3 describe the properties of $C$ modulo $p$ that make $109$ a convenient example (Theorem 2). T4 and T5 were noticed at $109$ and then written as conditions; a condition read off from one example tends to make that example unique. In particular T4 is tailored: the bound $c\le3$ and the exponent $j=\max(a,b)$ are what make $109$ the only solution. Without primitivity of $6$, the relation $6^j=2(p-1)$ also holds at other members, e.g. $3889$, $139969$, $839809$ and $5038849$, where $6$ is not primitive. We present Theorems 3 and 4 as complete descriptions of where these coincidences occur, not as evidence that $109$ is distinguished. Dropping T3, the smallest primes with T1 and T2 are $41$ and $61$.

**What is open.** Whether the structural family is infinite. Heuristically, about one ninth of Pierpont primes should be members (one third have golden roots by Lemma 6, and the root must be neither a square nor a cube); we measured 51 of 446 below $10^{60}$, about $0.114$. The infinitude of Pierpont primes is itself open, so a proof that the family is infinite is out of reach of current methods.

**Literature status.** Lemma 5 is due to Shanks [Sh72], whose table lists $109$ with Fibonacci primitive roots $11$ and $99$; primes with a Fibonacci primitive root are OEIS A003147, and their conjectured density $27A/38$ ($A$ Artin's constant) is proved under GRH [Le77; Mo04, §24]. Pierpont primes are OEIS A005109, and their infinitude is conjectured and open. Theorem 4 rests on the Birch–Tate formula [MW84; Wi90; RW00] via the companion note. Lemmas 6 and 7 and Theorems 1–3 are elementary. An earlier search of the OEIS (not repeated for this note) found no entry beginning $109, 3889, 10369$. We did not find Theorems 1, 3 or 4 stated in the sources above, and we did not search MathSciNet or zbMATH; they are elementary consequences of the definitions and known results, and we do not claim they are new.

## References

- [Le77] H. W. Lenstra Jr., *On Artin's conjecture and Euclid's algorithm in global fields*, Invent. Math. 42 (1977) 201–224.
- [Mo04] P. Moree, *Artin's primitive root conjecture — a survey*, arXiv:math/0412262.
- [MW84] B. Mazur, A. Wiles, *Class fields of abelian extensions of $\mathbb Q$*, Invent. Math. 76 (1984) 179–330.
- [RW00] J. Rognes, C. Weibel, *Two-primary algebraic $K$-theory of rings of integers in number fields*, with an appendix by M. Kolster, J. Amer. Math. Soc. 13 (2000) 1–54.
- [Sh72] D. Shanks, *Fibonacci primitive roots*, Fibonacci Quart. 10 (1972) 163–168, 181.
- [SS92] Z.-H. Sun, Z.-W. Sun, *Fibonacci numbers and Fermat's last theorem*, Acta Arith. 60 (1992) 371–388.
- [Wa60] D. D. Wall, *Fibonacci series modulo $m$*, Amer. Math. Monthly 67 (1960) 525–532.
- [Wi90] A. Wiles, *The Iwasawa conjecture for totally real fields*, Ann. of Math. 131 (1990) 493–540.
- OEIS Foundation, *The On-Line Encyclopedia of Integer Sequences*, sequences A003147 and A005109.
