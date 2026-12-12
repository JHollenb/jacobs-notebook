# The Chebyshev-Mirror Basis and Its Residue Reads

Jacob Hollenbeck

The second-kind Chebyshev recurrence gives an integer numeration system with a finite digit rule. We prove the greedy representation, give value-preserving carries, and use three periodic coefficient patterns to read residues from packed base-109 lanes. These are arithmetic identities. A comparison with binary arithmetic would also have to account for conversion and normalization. December 12 derivation and examples ([source 1](#notebook-source-1)) · [Native applications](109-arithmetic-monograph.md#14-native-applications)

## The greedy representation

Fix an integer $\gamma\ge2$. Put $W_{-1}=0$, $W_0=1$, and $W_{t+1}=\gamma W_t-W_{t-1}$ for $t\ge0$. Thus $W_t(\gamma)=U_t(\gamma/2)$, where $U_t$ is the Chebyshev polynomial of the second kind. The weights increase strictly and are unbounded, since $W_{t+1}-W_t=(\gamma-2)W_t+(W_t-W_{t-1})\ge1$.

**Theorem 1 (canonical packed digits).** Every integer $N\ge0$ has a unique representation $N=\sum_{t\ge0}d_tW_t$ with finitely many nonzero digits, $0\le d_t\le\gamma-1$, and no contiguous block $(\gamma-1)(\gamma-2)^m(\gamma-1)$ for any $m\ge0$. Digits are read from highest to lowest, with leading zeros ignored. The representation is greedy, taking the largest possible digit at each weight. Each digit fits in $M=\lceil\log_2\gamma\rceil$ bits. At $\gamma=2$ the weights are $t+1$ and the rule allows at most one nonzero digit.

*Proof.* The greedy remainder at lane $j$ is less than $W_{j+1}\le\gamma W_j$, so the digit is at most $\gamma-1$. A forbidden block from $j$ down to $i<j$ has value

$$
(\gamma-1)(W_j+W_i)+(\gamma-2)\sum_{t=i+1}^{j-1} W_t=W_{j+1}+W_{i-1}.
$$

The equality follows by telescoping $(\gamma-2)W_t=W_{t+1}-2W_t+W_{t-1}$. The block would exceed the available remainder at $j$. To prove uniqueness, let $A_\ell$ count legal strings of length $\ell$ including leading zeros, and let $B_\ell$ count those ending in $(\gamma-1)(\gamma-2)^m$. Appending the largest digit is forbidden on exactly $B_\ell$ strings. The new strings counted by $B_{\ell+1}$ come from $A_\ell-B_\ell$ allowed largest-digit appends and $B_\ell$ extensions by $\gamma-2$. Hence $B_{\ell+1}=A_\ell$ and $A_{\ell+1}=\gamma A_\ell-A_{\ell-1}$, with $A_0=1$ and $A_1=\gamma$. Therefore $A_\ell=W_\ell$. Greedy expansion of the $W_\ell$ integers in $[0,W_\ell)$ gives that many distinct legal strings of length $\ell$, exhausting the list. Choosing $\ell$ large enough to contain any two candidate strings proves uniqueness. ∎

## Multiplication by the recurrence parameter and carries

**Theorem 2 (two-sided shift).** For a finite digit string with value $N$, extend the digits by zero at $t=-1$ and beyond the support. Then

$$
\gamma N=\sum_{t\ge0}(d_{t-1}+d_{t+1})W_t.
$$

*Proof.* Substitute $\gamma W_t=W_{t-1}+W_{t+1}$ term by term and use $W_{-1}=0$. ∎

The coefficients on the right are provisional. A carry can remove $\gamma$ tokens at $t$ and send one to each neighboring lane, with the token at $-1$ discarded. This is the local rule of an abelian sandpile on a path. For a fixed value $N$, no positive coefficient can reach a lane with $W_t>N$. Each legal firing increases the padded coefficient string in descending lexicographic order, since its highest changed lane is $t+1$. There are only finitely many nonnegative strings of value $N$, so legal firing terminates. For order independence, compare a legal sequence to any stabilizing sequence at the first firing that would exceed the latter's count at some lane. At that point the lane itself has fired the same number of times and its neighbors have fired at most as often, so its coefficient is at most the stable final coefficient. This contradicts legality. Applying the argument in both directions gives the same firing counts and stable string. [Dhar's abelian sandpile model](https://doi.org/10.1103/PhysRevLett.64.1613)

Local stabilization can leave a forbidden block. For example, the two digits $(\gamma-1,\gamma-1)$ have value $W_2$ and neither digit can fire. The block identity in Theorem 1 gives a second carry. Replace the whole forbidden block by one token at $j+1$ and one at $i-1$, omitting the latter when $i=0$. This also increases lexicographic order and preserves the value. If either carry is applied whenever available, termination follows by the same finite-state argument, and Theorem 1 gives the unique terminal string. The argument gives no comparison of reversible gate count or normalization depth with binary carry-lookahead.

## Residue reads at the three neighboring moduli

**Theorem 3 (periodic zero lanes).** Every lane $t\equiv2\pmod3$ vanishes modulo $\gamma^2-1$, and every odd lane vanishes modulo $\gamma$. The following rows give the repeating coefficients of $W_t$ starting at $t=0$.

| Modulus | Repeating coefficients | Guaranteed zero positions |
|---|---|---|
| $\gamma-1$ | $1,1,0,-1,-1,0$ | $t\equiv2\pmod3$ |
| $\gamma$ | $1,0,-1,0$ | $t$ odd |
| $\gamma+1$ | $1,-1,0$ | $t\equiv2\pmod3$ |

*Proof.* Substitute $1$, $0$, or $-1$ for $\gamma$ in the recurrence to obtain the rows. For the product modulus, the recurrence gives $W_{t+3}=(\gamma^2-1)W_{t+1}-\gamma W_t$. Starting at $W_2=\gamma^2-1$ proves the stronger product-modulus vanishing even when the neighbors share a factor. ∎

At $\gamma=109$, the three reads determine $N\bmod L$, where $L=\operatorname{lcm}(108,109,110)=647{,}460$. The two neighboring moduli have common factor 2, so their product times 109 is $2L$. The combined weight row has period 12. Its entries are

$$
(1,109,11880,647351,623699,0,23761,109,635580,647351,647459,0).
$$

To read $N\bmod L$ from packed digits, cycle through this fixed table and skip zero entries. Multiply each digit by the listed residue with modular doubling and addition. Each such addition uses at most one conditional subtraction because both inputs are below $L$. This path uses no runtime division, including at the final reduction. A separate projection onto each neighboring modulus skips one third of the lanes, while the combined table skips one sixth. The division-free claim starts with the packed digits. The greedy encoder uses quotient operations.

For $837{,}289=70W_2+52W_1+21W_0$, the three reads are $73\bmod108$, $60\bmod109$, and $79\bmod110$, with combined residue $189{,}829$. The wheel tests divisibility by $2,3,5,11,109$, the primes dividing $L$. It supplies no test for a factor outside that wheel and no method for finding a mixed equal-trace return. The acquisition boundary ([source 2](#notebook-source-2))

## Product, determinant, and quadratic norm

With $\gamma=z+z^{-1}$ the polynomial $W_t$ becomes $z^t+z^{t-2}+\cdots+z^{-t}$. Multiplication pairs the exponents in these symmetric Laurent strings. Counting their multiplicities gives the Clebsch–Gordan identity

$$
W_aW_b=\sum_{k=0}^{\min(a,b)}W_{a+b-2k}.
$$

This is the product of the characters of the two irreducible $\mathrm{SU}(2)$ representations of highest weights $a,b$. It is an integer-polynomial identity, so it applies at each integral $\gamma$ and over quotient rings. The recurrence matrix has determinant one, giving $W_t^2-W_{t-1}W_{t+1}=1$ from the initial value at $t=0$.

Define $P_0=2$, $P_1=\gamma$, and $P_{t+1}=\gamma P_t-P_{t-1}$. For $\gamma=z+z^{-1}$, $P_t=z^t+z^{-t}$ and $(z-z^{-1})W_{t-1}=z^t-z^{-t}$, including $t=0$. Taking the difference of squares gives

$$
P_t^2-(\gamma^2-4)W_{t-1}^2=4.
$$

At $\gamma=109$, this is a Pell-type identity with $\gamma^2-4=11{,}877=3\cdot37\cdot107$. The norm-one unit is $(109+\sqrt{11877})/2$. At $\gamma=3$ the root is $\varphi^2$ and the same recurrence gives $W_t(3)=F_{2t+2}$. The Pell discriminant belongs to the chosen recurrence parameter.

## Reproduction

Run `python3 code/chebyshev_mirror_check.py` from this directory. The standard-library check enumerates legal strings at five bases, compares normalization orders, checks the wheel by independent integer reductions, and verifies the product, determinant, and Pell identities. It also checks the fixed-input triangle obstruction and the self-inverse exception for a lone gcd. [Executable check](checks/chebyshev_mirror_check.py)

## Source references

These paths are relative to the research workspace used for this manuscript. They identify the original working notes, scripts, and larger evidence archives.

- <a id="notebook-source-1"></a>Source 1 · `obsidian/blog/2026-12-12-051944-m-bit-base-109-the-chebyshev-mirror-basis-and-dsp-complexity.md`
- <a id="notebook-source-2"></a>Source 2 · `obsidian/blog/2026-12-11-082423-when-a-power-flips-only-one-side-of-a-product.md#the-fixed-input-triangle`
