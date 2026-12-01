# Chester, Lee, Pufu and Yacoby (arXiv:1406.4814), Eq. (C.33): two signs in the singlet channel of the long superblock

## Abstract

Appendix C of Chester, Lee, Pufu and Yacoby (CLPY) lists the superconformal blocks of the stress-tensor four-point function of three-dimensional $\mathcal N=8$ theories as finite sums of ordinary conformal blocks, one sum per R-symmetry channel. In the R-singlet channel $A_{00}$ of the long multiplet, Eq. (C.33), two factors carry the wrong sign: the $g_{\Delta+4,j-4}$ term contains $(\Delta-j-5)/(\Delta-j-6)$ where $(\Delta-j+5)/(\Delta-j+6)$ belongs, and the $g_{\Delta+8,j}$ term contains $1/(\Delta-j-6)$ where $1/(\Delta-j+6)$ belongs. As printed, both coefficients have a pole at $\Delta=j+6$, inside the unitary range, and the $g_{\Delta+8,j}$ coefficient is negative for $j+1<\Delta<j+6$. We show that the superconformal Ward identity of Dolan, Gallot and Sokatchev, together with the other five channels, fixes $A_{00}$ uniquely. We then check it as an exact power series in rational arithmetic. With the two signs corrected, every coefficient of the Ward-identity residual vanishes exactly, through total degree 12 to 18, at 12 pairs $(\Delta,j)$. As printed, between 6 and 42 coefficients are nonzero at each pair. The corrected block also reproduces the ratio that CLPY's own short-multiplet limit, Eq. (4.12), predicts; the printed block gives $-1/2$ of it. Every arXiv version prints the same factors.

## 1. The published equation

**Source.** S. M. Chester, J. Lee, S. S. Pufu and R. Yacoby, *The $\mathcal N=8$ superconformal bootstrap in three dimensions*, arXiv:1406.4814, published as JHEP 09 (2014) 143, DOI 10.1007/JHEP09(2014)143. Equation numbers are those of arXiv:1406.4814v3 (1 December 2014, the latest version, comment "v3 typos fixed"). The long-multiplet block is Eqs. (C.28)–(C.33), and $A_{00}$ is (C.33). The TeX of the six long-multiplet equations is identical in v2 and v3. v1 differs only in line breaks, and contains the same two factors.

The equation reads, as printed (each $g$ is a function of $(u,v)$):

$$
\begin{aligned}
A_{00}={}&g_{\Delta,j}+\frac{16(\Delta-j-1)\Delta(\Delta+3)(\Delta+j)}{7(\Delta-j)(\Delta+j+1)(2\Delta-1)(2\Delta+7)}\,g_{\Delta+2,j}\\
&+\frac{16(j-3)(j-2)(j-1)j\,\mathbf{(\Delta-j-5)}(\Delta-j+3)(\Delta-j+1)(\Delta-j-1)}{(2j-5)(2j-3)(2j-1)(2j+1)\,\mathbf{(\Delta-j-6)}(\Delta-j+4)(\Delta-j+2)(\Delta-j)}\,g_{\Delta+4,j-4}\\
&+\Big[\text{the }g_{\Delta+4,j-2},\ g_{\Delta+4,j},\ g_{\Delta+4,j+2},\ g_{\Delta+4,j+4},\ g_{\Delta+6,j}\text{ terms}\Big]\\
&+\frac{(\Delta-j+1)(\Delta-j-1)(\Delta-j+3)(\Delta-j+5)(\Delta+j)(\Delta+j+2)(\Delta+j+4)(\Delta+j+6)}{\mathbf{(\Delta-j-6)}(\Delta-j+4)(\Delta-j+2)(\Delta-j)(\Delta+j+1)(\Delta+j+3)(\Delta+j+5)(\Delta+j+7)}\\
&\qquad\times\frac{256(\Delta+3)^2(\Delta+4)^2(\Delta+5)^2(\Delta+6)^2}{(2\Delta+5)(2\Delta+7)^2(2\Delta+9)^2(2\Delta+11)^2(2\Delta+13)}\,g_{\Delta+8,j}.\qquad\text{(C.33)}
\end{aligned}
$$

The bold factors are the ones at issue. The bracketed terms and the other five channels (C.28)–(C.32) are not reproduced here. They are used verbatim, read mechanically from the arXiv TeX source, in the check script of Section 5.1. The printed denominator of the last term also has an unmatched closing parenthesis after $(\Delta+j+7)$. That slip is typographical only.

### 1.1 Notation

- $\mathcal O_{\mathbf{35}_c}$ is the superconformal primary of the stress-tensor multiplet. Its four-point function is $\frac{(Y_1\cdot Y_2)^2(Y_3\cdot Y_4)^2}{x_{12}^2x_{34}^2}\,\mathcal G(u,v;U,V)$ with $\mathcal G=\sum_{a=0}^{2}\sum_{b=0}^{a}A_{ab}(u,v)\,Y_{ab}(\sigma,\tau)$, $\sigma=1/U$ and $\tau=V/U$ (CLPY (2.4)–(2.7)). The $Y_{ab}$ are the quadratic $\mathfrak{so}(8)$ harmonic polynomials of CLPY (2.7). In particular, $Y_{00}=1$.
- Cross-ratios: $u=x\bar x$, $v=(1-x)(1-\bar x)$, $\sigma=\alpha\bar\alpha$ and $\tau=(\alpha-1)(\bar\alpha-1)$ (CLPY (2.9)–(2.10)).
- The superconformal Ward identity of Dolan, Gallot and Sokatchev, with $\varepsilon=\tfrac12$ in three dimensions, is (CLPY (2.11))
$$\Big(x\partial_x-\tfrac12\alpha\partial_\alpha\Big)\mathcal G(x,\bar x;\alpha,\bar\alpha)\Big|_{\alpha=1/x}=0.\qquad\text{(W)}$$
Each superconformal block satisfies (W) on its own (CLPY Section 4.1).
- $g_{\Delta,j}$ is the 3d conformal block, normalized as in CLPY Appendix A by the Jack-polynomial expansion $g_{\Delta,j}=\sum_{m,n\ge0}r_{mn}P^{(1/2)}_{\frac{\Delta+j}{2}+m,\frac{\Delta-j}{2}+n}(x,\bar x)$ with $r_{00}=4^{-\Delta}$.
- The long multiplet $(\Delta,j)^{[0000]}_{(A,0)}$ has even $j$ and unitarity bound $\Delta\ge j+1$.

## 2. The issue

The two bold factors have the wrong sign of the constant. With the printed factors:

1. **Poles inside the unitary range.** Both coefficients have a pole at $\Delta=j+6$, which lies above the unitarity bound $\Delta\ge j+1$. A superconformal block of a unitary multiplet has no singularity there. Every other coefficient in (C.28)–(C.33) is finite for all $\Delta>j+1$.
2. **Wrong signs.** Write $\Delta=j+1+y$ with $y>0$. The printed $g_{\Delta+8,j}$ coefficient contains the factor $1/(y-5)$, so it is negative for $0<y<5$. For $j\ge4$ the printed $g_{\Delta+4,j-4}$ coefficient contains $(y-4)/(y-5)$, so it is negative for $4<y<5$. All other coefficients of $A_{00}$ in (C.33) are positive throughout $y>0$, and so are the corrected forms of these two (Section 5.2).
3. **The Ward identity fails.** With the printed $A_{00}$, the long block does not satisfy (W). Section 5.1 gives the exact numbers.

## 3. Corrected form

In (C.33), replace

$$\frac{(\Delta-j-5)}{(\Delta-j-6)}\ \to\ \frac{(\Delta-j+5)}{(\Delta-j+6)}\quad\text{in the }g_{\Delta+4,j-4}\text{ term},\qquad \frac{1}{(\Delta-j-6)}\ \to\ \frac{1}{(\Delta-j+6)}\quad\text{in the }g_{\Delta+8,j}\text{ term}.$$

The corrected terms are

$$\frac{16(j-3)(j-2)(j-1)j\,(\Delta-j+5)(\Delta-j+3)(\Delta-j+1)(\Delta-j-1)}{(2j-5)(2j-3)(2j-1)(2j+1)(\Delta-j+6)(\Delta-j+4)(\Delta-j+2)(\Delta-j)}\,g_{\Delta+4,j-4},$$

$$\frac{(\Delta-j-1)(\Delta-j+1)(\Delta-j+3)(\Delta-j+5)}{(\Delta-j)(\Delta-j+2)(\Delta-j+4)(\Delta-j+6)}\cdot\frac{(\Delta+j)(\Delta+j+2)(\Delta+j+4)(\Delta+j+6)}{(\Delta+j+1)(\Delta+j+3)(\Delta+j+5)(\Delta+j+7)}\cdot\frac{256(\Delta+3)^2(\Delta+4)^2(\Delta+5)^2(\Delta+6)^2}{(2\Delta+5)(2\Delta+7)^2(2\Delta+9)^2(2\Delta+11)^2(2\Delta+13)}\,g_{\Delta+8,j}.$$

Everything else in (C.28)–(C.33) is unchanged.

## 4. Derivation

### 4.1 The Ward identity fixes $A_{00}$ once the other channels are given

Suppose two candidate singlet channels $A_{00}$ and $A'_{00}$ both satisfy (W) together with the same $A_{22},\dots,A_{10}$. Since $Y_{00}=1$ does not depend on $\alpha$, their difference $\delta A_{00}=A_{00}-A'_{00}$ must satisfy $x\partial_x\,\delta A_{00}(x,\bar x)=0$. So $\delta A_{00}$ does not depend on $x$, and by the symmetry $x\leftrightarrow\bar x$ it is a constant. But $\delta A_{00}$ is a finite sum of blocks $g_{\Delta+k,j'}$, each of which vanishes like $(x\bar x)^{(\Delta+k-j')/2}$ with $\Delta+k-j'>0$ as $x,\bar x\to0$. Hence $\delta A_{00}=0$. Given (C.28)–(C.32), there is exactly one $A_{00}$ that satisfies (W). Section 5.1 shows that the corrected (C.33) satisfies it and the printed one does not.

The same argument shows how a slip in $A_{00}$ shows up. The residual of (W) changes by exactly $x\partial_x\,\delta A_{00}$, which is nonzero whenever $\delta A_{00}\neq0$. So the residual of the printed block is $x\partial_x$ applied to the difference of the two bold terms. It first appears at the order of $g_{\Delta+4,j-4}$, which is relative order $x^{j+4}$ for $j\ge4$, or at the order of $g_{\Delta+8,j}$, relative order $x^{j+8}$, for $j=0,2$. Both are high orders in the small-$x$ expansion. This is why a floating-point test near $x=\bar x=\tfrac12$ sees only a small residual (Section 5.4).

### 4.2 Why the constants are $+5$ and $+6$

In the recurrence construction of CLPY Section 4.2 and Appendix D (following Dolan, Gallot and Sokatchev), a block $F_{r,s}\propto g_{\Delta+r+s,\,j+r-s}$ carries the factor $B^{\pm}_{\frac12(\Delta-j)-\varepsilon,\,s}$. For $s$ steps in the $\tfrac12(\Delta-j)$ direction, this is, up to a constant, the product $\prod_{i=0}^{s-1}\frac{\Delta-j-1+2i}{\Delta-j+2i}$. CLPY's tables follow this pattern wherever it applies:

- The $g_{\Delta+6,j-2}$ term of $A_{11}$, the $g_{\Delta+5,j-3}$ and $g_{\Delta+7,j-1}$ terms of $A_{10}$, and the $g_{\Delta+6,j}$ term of $A_{00}$ all carry $\frac{(\Delta-j-1)(\Delta-j+1)(\Delta-j+3)(\Delta-j+5)}{(\Delta-j)(\Delta-j+2)(\Delta-j+4)(\Delta-j+6)}$ or its three-factor truncation.
- The printed $g_{\Delta+8,j}$ term ($r=s=4$) already has, in its numerator, $(\Delta-j+5)$, and in its denominator, $(\Delta-j+4)(\Delta-j+2)(\Delta-j)$. The pattern requires $(\Delta-j+6)$ to complete it.
- The $g_{\Delta+4,j-4}$ term ($r=0$, $s=4$) takes four steps in the $\tfrac12(\Delta-j)$ direction and has numerator $(\Delta-j-1)(\Delta-j+1)(\Delta-j+3)$ and denominator $(\Delta-j)(\Delta-j+2)(\Delta-j+4)$. The fourth step requires $(\Delta-j+5)/(\Delta-j+6)$.

Both printed factors therefore look like a sign slip in transcription. Section 5.1 checks this exactly. The argument in this subsection is supporting, not a proof.

## 5. Independent checks

### 5.1 Exact series test of (W) (MEASURED)

The script `checks/chester-lee-pufu-yacoby-long-superblock-a00-signs/ward_check.py` does the following.

1. It reads the LaTeX of (C.28)–(C.33) verbatim from the arXiv source, saved as `clpy-appC-long-block.tex`, and parses it mechanically, so no coefficient is retyped. A linearity spot check at a rational point guards the parser.
2. For rational $\Delta$ and integer $j$, it expands every block in Jack polynomials with CLPY's recursion and normalization, in exact rational arithmetic.
3. It forms $\mathcal G=\sum A_{ab}Y_{ab}$ and evaluates $x^2\big[(x\partial_x-\tfrac12\alpha\partial_\alpha)\mathcal G\big]_{\alpha=1/x}$, divided by the common prefactor $4^{-\Delta}(x\bar x)^{(\Delta-j)/2}$, as a polynomial in $x,\bar x,\bar\alpha$. Every coefficient up to total degree $N$ is exact, with no truncation error.

The results are:

| $j$ | $\Delta$ | $N$ | corrected: nonzero coefficients | printed: nonzero coefficients | printed, lowest nonzero coefficient |
|---|---|---|---|---|---|
| 0 | 4/3, 11/2, 37/5 | 12 | 0 of 206 (each $\Delta$) | 6 of 206 | $x^6\bar x^4$: $-7.6\times10^{-6}$, $-9.0\times10^{-4}$, $+4.5\times10^{-4}$ |
| 2 | 10/3, 15/2, 47/5 | 14 | 0 of 266 | 12 of 266 | $x^6\bar x^6$: $-5.3\times10^{-6}$, $-3.9\times10^{-4}$, $+1.9\times10^{-4}$ |
| 4 | 16/3, 19/2, 57/5 | 16 | 0 of 326 | 28 of 326 | $x^6\bar x^4$: $-8.2\times10^{-5}$, $-1.3\times10^{-2}$, $+6.8\times10^{-3}$ |
| 6 | 22/3, 23/2, 67/5 | 18 | 0 of 386 | 42 of 386 | $x^6\bar x^6$: $-4.8\times10^{-5}$, $-7.7\times10^{-3}$, $+4.0\times10^{-3}$ |

The values $\Delta=j+\tfrac{11}{2}$ lie between the printed zero at $\Delta=j+5$ and the printed pole at $\Delta=j+6$, and $\Delta=j+\tfrac{37}{5}$ lies above the pole. The other five channels pass jointly with the corrected $A_{00}$, so the test also confirms the transcription of (C.28)–(C.32). The script runs in about 5 s.

### 5.2 Signs in the unitary range (CHECKED, symbolic)

With $y=\Delta-j-1>0$, the script prints the two coefficients in factored form.

- Printed: the $g_{\Delta+4,j-4}$ coefficient is $\propto y(y+2)(y+4)(y-4)/\big[(y-5)(y+1)(y+3)(y+5)\big]$, and the $g_{\Delta+8,j}$ coefficient carries $1/(y-5)$.
- Corrected: the factors become $y(y+2)(y+4)(y+6)/\big[(y+1)(y+3)(y+5)(y+7)\big]$ and $1/(y+7)$. For $j\ge4$ both coefficients are then manifestly positive for every $y>0$, as are all other coefficients of $A_{00}$. For $j=0,2$ the prefactor $(j-3)(j-2)(j-1)j$ removes the $g_{\Delta+4,j-4}$ term.

Near the unitarity bound ($y\to0$), the printed $g_{\Delta+8,j}$ coefficient is $-7/5$ times the correct one, and the printed $g_{\Delta+4,j-4}$ coefficient is $14/15$ of it.

### 5.3 CLPY's own short-multiplet limit, Eq. (4.12) (CHECKED)

CLPY obtain the $(B,+)$ block from the long block by setting $\Delta=-2+cj$, taking $j\to0$ and then $c\to\infty$, and they print the results channel by channel in Eqs. (4.7)–(4.12). In that limit the only source of $g_{6,0}$ in $A_{00}$ is the $g_{\Delta+8,j}$ term, and the only source of $g_{4,0}$ in $A_{20}$ is the $g_{\Delta+6,j}$ term. In Eqs. (4.9) and (4.12), the ratio of these two coefficients is $\frac{128(2c-1)(c+1)/(18375c(c-1))}{8(2c-1)(c+1)/(45c(c-1))}=\frac{48}{1225}$. Taking the same limit of the tabulated coefficients gives $48/1225$ with the corrected $A_{00}$ and $-24/1225$ with the printed one.

Each of the two limits, taken alone, differs from Eqs. (4.9) and (4.12) by the same factor $(2c-1)/c$. We did not trace the origin of this common factor. The check above uses only the ratio, which does not depend on it.

### 5.4 Floating-point test (MEASURED earlier, not rerun for this note)

An earlier independent float64 implementation of the same blocks evaluated the relative residual of (W) at three points with $x\ne\bar x$, for $j=0,\dots,8$. The residual was at most $4.2\times10^{-15}$ for all CLPY superblocks with the corrected $A_{00}$, and between $2.1\times10^{-9}$ and $8.7\times10^{-7}$ with the printed $A_{00}$. The printed residual is small there because the wrong terms enter only at high order in $x$ (Section 4.1). A float64 linear program built from the corrected blocks reproduced CLPY's lower bounds on $c_T$ at $\Lambda=15,17,19$ (17.02, 16.95, 16.67) to four digits.

## 6. Impact

- **What is affected.** Only the printed formula (C.33) is wrong. A reader who implements Appendix C as printed gets a long block that violates the Ward identity. Its singlet channel has the wrong sign in the $g_{\Delta+8,j}$ term for $j+1<\Delta<j+6$, a pole at $\Delta=j+6$, and, for $j\ge4$, a negative $g_{\Delta+4,j-4}$ coefficient for $j+5<\Delta<j+6$. In a numerical bootstrap, the pole sits inside the range of $\Delta$ that a functional must be positive on.
- **What is not affected.** CLPY derived the long block twice: from the Ward identity on a series ansatz (Section 4.1) and from the Dolan–Gallot–Sokatchev solution (Section 4.2). They state that the two results agree. Their published $c_T$ bounds are reproduced with the corrected block (Section 5.4). So the slip appears to be in the typeset table only, not in the code behind the paper's numerics (ASSERTED from this agreement, not from inspecting their code).
- **Later work.** Agmon–Chester–Pufu (arXiv:1711.07343, arXiv:1907.13222), Alday–Chester–Raj (arXiv:2107.10274, arXiv:2207.11138) and Chester–Dempsey–Pufu (arXiv:2412.14094) cite CLPY for the $\langle SSSS\rangle$ superblocks but do not reprint the long $A_{00}$, so they neither repeat nor correct it. Chester's arXiv:1803.01379 keeps the long block, with the same two factors, in commented-out TeX that does not appear in the paper.
- **A further slip, same appendix.** The header above Eqs. (C.16)–(C.21) labels the $(A,+)$ multiplet $(j+2,j)^{[0200]}_{(A,+)}$, while CLPY's Tables 3 and 6 give $(j+2,j)^{[0020]}_{(A,+)}$. This is a label only. The $(A,+)$ blocks (C.16)–(C.21) themselves pass (W) in the floating-point test of Section 5.4, at the $10^{-16}$ level for $j\le6$.

## 7. Errata search

The search was run on 2026-12-01.

- **arXiv.** The versions of arXiv:1406.4814 are v1 (18 June 2014), v2 (7 July 2014, "refs added, minor improvements") and v3 (1 December 2014, "typos fixed"). We compared the TeX source of all three. The two factors are present in each.
- **Journal version.** JHEP 09 (2014) 143 was published before v3. The publisher's site refused automated access, so the journal text was not inspected. The INSPIRE record lists no erratum.
- **Later papers.** We checked the TeX sources of the later same-group papers listed in Section 6, together with arXiv:1412.0334, 1804.00949, 1906.07195, 2011.05728, 2103.01969 and 2312.13112. None of them reprints or corrects the long $A_{00}$. M. Woolley, arXiv:2601.15407, re-derives $\mathcal N=8$ superblocks in a reduced-correlator form and says it corrects typos in CLPY's recurrence relations (Appendix D). It does not mention Appendix C or these factors.
- **Citing papers.** An INSPIRE full-text search of the papers citing CLPY for "typo" or "misprint" returned 18 records. None of the ones we opened concerns Appendix C. Web searches found no erratum.

We found no published correction.

## 8. References

1. S. M. Chester, J. Lee, S. S. Pufu and R. Yacoby, *The $\mathcal N=8$ superconformal bootstrap in three dimensions*, arXiv:1406.4814 (v1–v3); JHEP 09 (2014) 143, DOI 10.1007/JHEP09(2014)143. Eqs. (2.4)–(2.11), (4.7)–(4.12), Appendix A (blocks), Appendix C (C.16)–(C.33).
2. F. A. Dolan, L. Gallot and E. Sokatchev, *On four-point functions of 1/2-BPS operators in general dimensions*, arXiv:hep-th/0405180; JHEP 09 (2004) 056. The Ward identity (W) and its solution.
3. F. A. Dolan and H. Osborn, *Conformal partial waves and the operator product expansion*, arXiv:hep-th/0309180; Nucl. Phys. B 678 (2004) 491. Jack-polynomial expansion of conformal blocks.
4. M. Woolley, *Reduced superblocks at next-to-next-to-extremality for all maximally supersymmetric CFTs*, arXiv:2601.15407.

## Appendix A. Running the check

From `quantum/equations/checks/chester-lee-pufu-yacoby-long-superblock-a00-signs/`, run `python3 ward_check.py`. It needs Python 3 and sympy, and runs in about 5 s. Output, abridged:

```
parsed channels and number of conformal blocks: {'22': 1, '21': 4, '20': 5, '11': 9, '10': 12, '00': 9}
j=0 Delta=4/3 N=12 | corrected: all 206 coefficients = 0 | printed: 6 of 206 nonzero, first at x^6 xb^4 ab^0 = -7.571030812033129e-06
j=4 Delta=19/2 N=16 | corrected: all 326 coefficients = 0 | printed: 28 of 326 nonzero, first at x^6 xb^4 ab^0 = -0.013004249754821838
j=6 Delta=67/5 N=18 | corrected: all 386 coefficients = 0 | printed: 42 of 386 nonzero, first at x^6 xb^6 ab^0 = 0.004011298490748943
...
printed ratio of g_{6,0} in A00 to g_{4,0} in A20 in the (B,+) limit: -24/1225 (CLPY (4.9),(4.12): 48/1225)
corrected ratio of g_{6,0} in A00 to g_{4,0} in A20 in the (B,+) limit: 48/1225 (CLPY (4.9),(4.12): 48/1225)
```
