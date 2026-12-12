# A fixed fiber at 109 and growing stable discriminants

Jacob Hollenbeck

The arithmetic star determines a local intersection length even when its residue readout has stopped changing. A genus-two family realizes that length as the thickness of a split node. Choosing new global parameters in the same local congruence class gives infinitely many curves with stable discriminant below twice the logarithm of their bad-prime support. This is an arithmetic application of the gluing calculation.

## Local thickness

Let $p=109$ and use the three branches

$$
f(X)=X^2+X-1,\qquad G(X)=X^{36}-X^{18}+1,\qquad H(X)=(X-10)^2-p,\qquad P=fGH.
$$

Their reductions meet at $X=10$. The curve family is

$$
C_A:\quad y^2=(x^2-A)r(x),\qquad r(x)=(x-1)(x-2)(x-3)(x-6),
\qquad A\notin\{0,1,4,9,36\}.
$$

For $n\equiv10\bmod p$, the simple roots of $f$ and $G$ lift by Hensel's lemma, since $f'(10)\equiv21$ and $G'(10)\equiv68\bmod p$. The two lifts modulo $p^2$ are $10+83p$ and $10+78p$. Therefore at most one unramified factor has valuation greater than one, and its valuation is the agreement depth with its lifted root. The factor $H(n)/p$ is $-1\bmod p$. Thus $v_p(P(n))=M+2$ if the closer unramified root agrees with $n$ to exactly $M$ digits. Taking $n=10$ gives $M=1$. At each larger $M$, choose an integer with the first $M$ digits of the golden lift and a different next digit. At any $A$ with $v_p(A)>0$, $r(0)=36$ is a square unit and the completed node admits coordinates $u=y/\sqrt{r(x)}-x$ and $v=-y/\sqrt{r(x)}-x$, giving $uv=A$. Its normalization is the same elliptic curve $w^2=r(x)$, with preimages $w=\pm6$ over the node. The node is split and has thickness $v_p(A)$.

For primes $\ell$ outside $S=\{2,3,5,7\}$, the five residues $0,1,4,9,36$ are distinct and the fixed roots do not meet their negatives. If $\ell\mid A$, the two moving roots collide and the node has thickness $v_\ell(A)$. If $\ell\mid A-j^2$ for $j\in\{1,2,3,6\}$, a moving root $s=\sqrt A$ meets $j$. Centering the two factors at $(s+j)/2$ gives a node parameter with valuation $2v_\ell(s-j)=2v_\ell(A-j^2)$. These fibers are stable and irreducible with connected genus-one normalization. At all other primes outside $S$ the cover is smooth. The thickness in either bad case is the valuation of

$$
D(A)=\operatorname{disc}_x((x^2-A)r(x))
=57600\,A(A-1)^2(A-4)^2(A-9)^2(A-36)^2 .
$$

## Congruent lifts with controlled support

**Theorem.** Fix $m\ge3$ and an original input $n_m$ with $v_p(P(n_m))=m$. Among integers

$$
A\equiv P(n_m)\pmod{p^{m+1}},\qquad A\equiv-1\pmod{44100},
$$

a positive proportion have all five of $A,A-1,A-4,A-9,A-36$ squarefree away from $S\cup\{p\}$. For these, with $B=\sum_{\ell\text{ bad for } C_A}\log\ell$ and $\delta_{\rm st}$ the normalized stable node thicknesses weighted by $\log\ell$,

$$
\delta_{\rm st}(C_A)-2B(C_A)
=(2m-2)\log p-\log A-\tfrac{19}{12}\log2+4\log5.
$$

In particular $\delta_{\rm st}<2B$ on all sufficiently large squarefree lifts at every fixed depth.

**Proof.** The congruences give a single progression modulo $Q=44100p^{m+1}$. For $\ell\nmid Q$, each shift rules out one class modulo $\ell^2$ of the progression index. The five classes are distinct. The finite-prime density is the product of $1-5/\ell^2$. In a block $A\in[X,2X]$, summing the excluded counts for $\ell>Z$ costs $O_Q(X\sum_{\ell>Z}\ell^{-2}+\sqrt X)$. Taking $Z$ to infinity after $X$ gives the positive full product.

The congruence at 3 gives one collision between 3 and 6, of thickness 2. At 5 there are three collisions of thickness 2, since the fixed pair $(1,6)$ and the moving roots at 2 and 3 all have separation of valuation one. At 7 the branch points are distinct. At 2 the three close pairs are $\{2,6\}$ with separation valuation 2, $\{1,3\}$ with valuation 1, and $\{\sqrt A,-\sqrt A\}$ with valuation 1. The latter two pairs lie at separation valuation $1/2$. Stabilizing the marked base gives even edge lengths $(5/2,1/2,1/2)$ and odd length zero. In the coordinate $z=\sqrt2(x-2)/(x-1)$ with $Z=y(z-\sqrt2)^3/2$, the coefficients of $z^2,z^3,z^4$ in $Z^2$ are $b=21A-68$, $c=\sqrt2(48-20A)$ and $d=(33A-53)/2$. Thus $b,d$ are units and $v_2(c-2\sqrt{bd})=1$. Substitution in Gehrunger's case V gives two genus-one components meeting at a separating node of normalized thickness $5/12$. [Dyadic classification, Figure 10](https://arxiv.org/pdf/2507.02426v2#page=19)

Put $U(A)=A(A-1)(A-4)(A-9)(A-36)$. The valuations at $2,3,5,7,p$ are $2,0,2,0,m$, respectively. Since 3 contributes a bad prime through the fixed roots and $\operatorname{ord}_2 D=12$, the preceding local data give

$$
B=\log U(A)-(m-1)\log p+\log(3/10),\qquad
\delta_{\rm st}=\log D(A)-\tfrac{139}{12}\log2.
$$

Subtracting twice the first identity from the second gives the theorem. $\square$

For simultaneous growth of the depth, the interval $[400Q^2,800Q^2)$ contains $400Q$ candidates. Excluding every possible $\ell^2$ outside $Q$ costs at most $5\sum_{11\le\ell<29Q}(400Q/\ell^2+1)<345Q$, with the sum taken over primes and bounded by the integer sum. Thus one can choose a lift with $\log A=2m\log p+O(1)$ at every depth. It gives $\delta_{\rm st}=18m\log p+O(1)$ and $B=9m\log p+O(1)$ with uniform errors.

The same lifts have stable Faltings height $h_{\rm Fal}^{\rm st}(\operatorname{Jac} C_A)=\frac29B-\frac12\log B+O(1)$. The finite part of $10h_{\rm Fal}^{\rm st}$ uses thickness with one extra copy of the separating thickness at 2. At infinity set $t=1/A$ and use $u=1/x$. Over $\mathbb C$ the rescaled equation becomes $V^2=(u^2-t)\prod_j(1-ju)$ with a single nonseparating node at $t=0$. The Igusa form $\chi_{10}$ has order one at the boundary, and its Petersson factor contributes $(\log A)^5$ in the norm. Thus $-\log\|\chi_{10}\|=\log A-5\log\log A+O(1)$, giving the displayed height upon adding the finite part. [Discriminant section and height](https://arxiv.org/pdf/1506.02485#page=23) · [Nonseparating degeneration](https://arxiv.org/pdf/1207.2353#page=16)

## Original polynomial inputs

On the original depth progression, $A=P(n)$ is required to have degree forty in $n$. The congruent-lift sieve varies $A$ freely in a progression. For the original family, the target $\delta_{\rm st}\le(10+\varepsilon)B$ infinitely often for every $\varepsilon>0$ corresponds to $\limsup B(P(n))/\log n\ge36$ in each fixed depth, since $\delta_{\rm st}=360\log n+O(1)$ in the specified progression. This criterion asks for a lower bound on the support of five dependent polynomial values along a single progression. The squarefree sieve for the congruent lifts applies to five linear shifts of a free parameter.

The [finite replay](checks/genus-two-discriminants/check.py) checks the local normal form, discriminant, congruence construction and both lifted branches at the tested depths.
