# Signal-processing realizations of trace and mirror reads

Jacob Hollenbeck

The trace polynomial $D_m$, the Lucas recurrence, and the signed polarization in [the main paper](linearization-boundary-paper.md#41-the-trace-coordinate-and-dickson-polynomials) have discrete-time signal counterparts. This note gives the operator and coefficient correspondence in each case.

## Inversion and Nyquist folding

For a length-$L=2\gamma$ DFT, the samples of the mode at bin $k$ are $u_k^j$, where $u_k=\exp(2\pi i k/L)$. The bin $k^*=2\gamma-k$ gives the conjugate mode, since $u_{k^*}=u_k^{-1}=\overline{u_k}$. The Nyquist bin is $k=\gamma$. Real input has conjugate Fourier coefficients on the two bins, with singleton bins at zero and Nyquist. The trace $T(u)=u+u^{-1}$ keeps the even part and $u-u^{-1}$ keeps the odd part. Taking only the cosine record folds the pair. Keeping both quadratures distinguishes it. The same inversion on a finite-field cyclic group is algebraic, with Frobenius acting as inversion on the norm-one group of a quadratic extension.

## Chebyshev recurrence and the two-pole transfer

Set $W_{-1}=0$, $W_0=1$, and $W_{t+1}=\gamma W_t-W_{t-1}$ so $W_t=\mathcal U_{t+1}(\gamma)=U_t(\gamma/2)$ in the notation of Lemma 4.2. The impulse response of the recurrence has formal transfer function

$$
\sum_{t\ge0}W_t z^{-t}=H(z)=\frac{1}{1-\gamma z^{-1}+z^{-2}}.
$$

The state update is $(x,y)\mapsto(\gamma x-y,x)$, with determinant one and inverse $(x,y)\mapsto(y,\gamma y-x)$. It gives $W_t^2-W_{t-1}W_{t+1}=1$ exactly over the integers and modulo any modulus. Over a fixed modulus the steps introduce no rounding error when the arithmetic implements that ring. For a real Goertzel recurrence the coefficient is $2\cos\omega$. At $\gamma=109$ the causal real response instead grows because a pole lies outside the unit circle. The determinant identity does not bound fixed-point coefficient error, rounding, or overflow. [Goertzel's two-pole recurrence](https://doi.org/10.2307/2310304)

On coefficients in the $W_t$ basis, multiplication by the *value* $\gamma$ adds the two neighboring coefficients before normalization. This is a centered two-tap FIR with interior response $z+z^{-1}$. The shift needs only $\gamma W_t=W_{t-1}+W_{t+1}$ and $W_{-1}=0$. The hidden-information companion gives the positional carry rule and its division-free residue read. [The Chebyshev-mirror basis](../hidden-information/chebyshev-mirror-basis.md)

## Time-varying coefficients and period reads

For $x_{t+1}=\gamma_t x_t-x_{t-1}$, the determinant-one update preserves the two-solution Wronskian $x_{t+1}y_t-x_ty_{t+1}$. Along one sequence, the Cassini expression $I_t=x_t^2-x_{t-1}x_{t+1}$ obeys

$$
I_t-I_{t-1}=(\gamma_{t-1}-\gamma_t)x_tx_{t-1}.
$$

With initial values $0,1$, coefficients $3,4$ give $0,1,3,11$ and change $I$ from $1$ to $-2$. Also, coefficients $1,-1$ each give elliptic steps, while their product has trace $-3$ and a growing eigenmode. The frozen recurrence type can therefore differ from that of the product.

Signed alias bins at coprime sampling rates recover an integer frequency modulo the product of the rates. At rates 5 and 7, frequencies 2 and 23 give signed bins $(2,2)$ and $(-2,2)$, with equal magnitude records. The sign restores CRT uniqueness below 35. This uses two uniform sampling blocks with calibrated phase.

For squarefree $N$ and a unit $u$, the trace sequence $T(u^n)\bmod N$ has period $\operatorname{ord}_N(u)$. If a shift $h$ preserves the sequence, its value at $n=0$ gives $(u^h-1)^2=0\bmod N$, so $u^h=1$ in every field factor. The real signal formed from canonical residues can have power at proper divisors of its period. For $u=2$ modulo 35 the period is 12 and the average projection onto $(-1)^n$ is $-35/12$. The centered lag-one covariance is $-25/144$. A Ramanujan bank detects such divisor components, while the full period is the least common multiple of the occupied reduced Fourier denominators. [Ramanujan filter banks](https://systems.caltech.edu/dsp/astemp/astemp2.pdf)

## The signed read and balanced homodyne

Write $P_2(x)=x^2-2=D_2(x)$. With a calibrated reference $h$,

$$
P_2(x+h)-P_2(x)-P_2(h)+P_2(0)=2xh,\qquad P_2(x+h)-P_2(x-h)=4xh.
$$

The first is the mixed square-law read. The second is its balanced version. In complex optical amplitudes the balanced intensity difference is proportional to $|x+h|^2-|x-h|^2=4\operatorname{Re}(x\overline h)$. The reference phase selects one quadrature. Over $\mathbb Z/p^e$ with odd $p$, a unit reference inverts the mixed read. If $h=p^s b$ with $b$ a unit, a read modulo $p^{e+s}$ determines $x\bmod p^e$ by dividing out $p^s$ and inverting $2b$. With only $e+s-1$ output digits, $x$ and $x+p^{e-1}$ agree. This precision statement is about the scalar read. The group trace has its own polarization and hypotheses in Theorem 4.3(6). [Balanced homodyne](https://doi.org/10.1364/OL.8.000177)

## A cosine number-theoretic transform on the norm-one group

Let $p$ be odd and let $L=p+1=2^s$. The kernel of the norm $\mathbb F_{p^2}^\times\to\mathbb F_p^\times$ is cyclic of order $L$. Choose a generator $u$ and define $\widehat f(k)=\sum_{j=0}^{L-1}f(j)u^{jk}$. Frobenius gives $\widehat f(k)^p=\widehat f(-k)$ for $f$ valued in $\mathbb F_p$. If $f(j)=f(-j)$ under cyclic indexing, then $\widehat f(k)=\widehat f(-k)$, so the spectrum lies in $\mathbb F_p$ and is even. The inverse has kernel $u^{-jk}$ and normalization $L^{-1}$, which exists. It preserves the same even subspace. Thus the $L/2+1$ samples with $0\le k\le L/2$ are an invertible read of the $L/2+1$ independent even coefficients.

Pairing the terms $j$ and $L-j$ gives the cosine kernel explicitly:

$$
\widehat f(k)=f(0)+(-1)^k f(L/2)+\sum_{j=1}^{L/2-1} f(j)D_j(T(u^k)),
\qquad T(v)=v+v^{-1}.
$$

Radix-two butterflies implement the forward and inverse in $O(L\log L)$ extension-field operations. At fixed extension degree two each butterfly uses a constant number of base-field operations. Mersenne primes give such lengths, even though a primitive length-$L$ root does not lie in $\mathbb F_p$ for odd $p$. This is the even part of a cyclic NTT. For a linear convolution of symmetric Laurent series, use an available power-of-two length larger than the width of the output support to avoid wraparound. Returning exact integer coefficients also requires enough modulus coverage. This field-operation bound leaves binary conversion and canonical carry costs to be counted separately. [Finite-field cosine transforms](https://arxiv.org/abs/1503.03763)

## Information retained by a reversible trace read

Over an odd prime field, $T(v)=T(u)$ is equivalent to $(v-u)(v-u^{-1})=0$ for nonzero $u,v$. Away from $u^2=1$, the fiber has size two. An in-place read that replaces $u$ by its trace must preserve a two-valued branch label, or other information that distinguishes those inputs. For a squarefree product of $r$ odd primes the fiber has size $2^r$ when every local input is non-self-inverse. The branches are independent by the Chinese remainder theorem. A standard reversible oracle instead keeps the input and sends $(u,y)$ to $(u,y\mathbin{\mathrm{xor}}\operatorname{enc}(T(u)))$, a permutation on encoded basis states.

The consecutive trace pair $(P_m,P_{m+1})$ is one reversible recurrence state occupying two residue registers. Its update is an invertible basis-state map. Register count for this construction is separate from an ancillary-space lower bound for computing the trace. The same distinction holds for bidirectional carry normalization. A reversible implementation needs enough information to undo any destructive normalization it actually performs. Comparing its uncomputation cost with binary carry-lookahead requires a circuit and a specified resource measure. [Bennett on retaining inputs and uncomputing scratch](https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html)

[Executable checks](verification/signal_processing_check.py) compare the radix-two transform to direct evaluation and check the folded kernel, time-varying examples, modular trace period and covariance, precision boundary, and reversible update.
