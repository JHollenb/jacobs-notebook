# The Golden Bridge reduces a BTZ quantum witness to two real matrices

The frozen compact BTZ receiver takes one photon encoded across two independent rails. It keeps the two-dimensional one-photon output and flags the rest as erasure. For this receiver the real vacuum covariance and the real transfer from the incident packet determine the quantum Bell witness exactly. A Golden Bridge half-tick changes the coordinates of both matrices and of the detector. In this frame the quantum read is a real two-by-two calculation, and the signed errors can be paired with adjoint histories before taking absolute values. [Original receiver and projected proof](../btz-outgoing-field-recovery-and-meter-bound.md) · [Golden Bridge metaplectic lift](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md#a2-the-real-metaplectic-kernel-and-phase-recovery)

## Carry the same detector across the bridge

Use $C=\begin{pmatrix}1&1\\1&2\end{pmatrix}$ and $\varphi=(1+\sqrt5)/2$. The real half-tick is

$$
B=C^{1/2}=\frac{C+I}{\sqrt5},\qquad
\operatorname{spec}B=(\varphi,\varphi^{-1}).
$$

Let $R$ be the two canonical rows pulled back from one output mode, and let $Q$ have the two orthonormal real quadratures of the incoming packet as columns. The real data are $V=RR^{\mathsf T}/2$ and $T=RQ$. In the golden frame they are $V_B=BVB^{\mathsf T}$ and $T_B=BT$. Weyl covariance gives the same pulled-back displacement $R^{\mathsf T}\xi=(BR)^{\mathsf T}B^{-\mathsf T}\xi$. Thus the Weyl tests of the physical detector must carry $B^{-\mathsf T}\xi$ in the new coordinates. The vacuum contribution of the output photon-number test, originally $I/2$, becomes $BB^{\mathsf T}/2$. This is the metaplectic identification between the real map and the quantum read. The phase-space transformation applies to the detector and preserves all reference matrix elements of the instrument, including the off-diagonal ones. [Bridge kernel and conventions](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md#a2-the-real-metaplectic-kernel-and-phase-recovery) · [Weyl covariance](https://link.springer.com/article/10.1007/s11005-021-01410-4)

The continuum statement at this step concerns a finite set of regular canonical output modes, even when their rows are vectors on a continuum one-particle space. The canonical modes and the matched real blocks still have to exist in the physical representation.

## Compute receipt and Bell overlap in real arithmetic

For either frame use $B$ as above or set $B=I$. Define

$$
\begin{aligned}
D_B&=V_B+BB^{\mathsf T}/2,&
d&=\det D_B,&
K&=D_B^{-1},\\
H&=B^{\mathsf T}KT_B,&
r&=\tfrac12\operatorname{tr}(B^{\mathsf T}KB),&
s&=\tfrac12\operatorname{tr}(T_B^{\mathsf T}KT_B),\\
A&=(1-r)(1-s),&
q&=\tfrac12\|H\|_F^2,&
j&=\det H.
\end{aligned}
$$

The total success probability $p$ and the unnormalized overlap $a$ with the original $\Phi^+$ Bell vector are

$$
p=\frac{2A+q}{d},\qquad
a=\frac{A+(3q+j)/2}{2d}.
$$

For the proof work first in the original frame. Set $c=(i,-1)/\sqrt2$ and $u=cT^{\mathsf T}$ as row vectors. The single-rail vacuum-to-vacuum, vacuum-to-one, one-to-vacuum and one-to-one reads, in that order, are

$$
d^{-1/2},\quad
d^{-1/2}(1-r),\quad
d^{-1/2}(1-s),\quad
d^{-1/2}(A+q).
$$

The Wick pairings of the two linear Weyl insertions are $\alpha=cKu^{\mathsf T}$ and $\beta=cK\bar u^{\mathsf T}$. Their squared magnitudes satisfy $|\alpha|^2+|\beta|^2=q$ and $|\beta|^2-|\alpha|^2=j$ by expanding two complex products of a real two-by-two matrix. Independent rails give success diagonal weights $(A+q)/(2d)$ and $A/(2d)$ for the correct and flipped rails, respectively. The off-diagonal element in the correct rail block is $|\beta|^2/(2d)$. Taking the trace and the $\Phi^+$ overlap yields the two formulas. Congruence by $B$ preserves $d$, $r$, $s$ and $H$ with the transformed vacuum term, proving the golden-frame formulas. The signed rate witness is $-1+g_0a+g_s(p-a)$ with $g_0=\log_2(19/5)$ and $g_s=-\log_2(15)$. [Existing two-observable coherent-information bound](../btz-outgoing-field-recovery-and-meter-bound.md#a-direct-two-observable-bound-for-the-limiting-rate) · Original quantum Wick contractions ([source 1](#notebook-source-1))

## Pair cutoff errors with the receiver

For an exact step $L_j$, take an orthogonal retained projection $P$ and $Q_0=1-P$. Start the compared paths with endpoints in $P$. Propagate the trial states with $PL_jP$ and their adjoints with $PL_j^{*}P$. Denote their values by $\tilde x_j,\tilde y_{j+1}$. Their stored residuals are $r_j=Q_0L_j\tilde x_j$ and $s_j=Q_0L_j^*\tilde y_{j+1}$. If $U(k,j+1)=L_{k-1}\cdots L_{j+1}$, the exact scalar defect satisfies

$$
\langle y_N,x_N-\tilde x_N\rangle
=\sum_{j<k}\langle s_k,U(k,j+1)r_j\rangle .
$$

Indeed, one telescoping sum pairs $r_j$ with the full backwards path at $j+1$. Its retained approximation is orthogonal to $r_j$. Substitution of the backwards error propagation gives the second sum. For continuous-time evolution $\dot x=Gx$ the analogous double integral has residuals $Q_0G(t)\tilde x(t)$ and $Q_0G(t)^*\tilde y(t)$. The result holds for bounded integrable generators and extends to any common invariant domain that justifies Duhamel on the compared histories. Nonzero omitted endpoints produce separate linear terms. [Adjoint residual method](https://doi.org/10.1137/S1064827503420969)

The pullback starts at the output collector and ends on the input space. The two packet quadratures give the transfer defect. The two final trial rows give the covariance cross term. Writing $R=\tilde R+E$ leaves

$$
V-\tilde V=\tfrac12(\tilde R E^{\mathsf T}+E\tilde R^{\mathsf T})+\tfrac12 EE^{\mathsf T}.
$$

The full two-by-two covariance enclosure therefore still needs a bound on the squared row error. One option is to follow the omitted block $h_{j+1}=Q_0L_jQ_0h_j+r_j$ with $h_0=0$. The corrected trial $\tilde x_j+h_j$ then has only retained backfeed $PL_jh_j$ as its step defect. This can be weighted by the same propagator bound or used as a new trial in the two-sided identity. The finite projection of the full midpoint step also differs from the original midpoint step of the projected generator. Here that difference is exactly $\Delta t^2 PGQ_0GP/2$ because both midpoint generators have vanishing cube. The replay keeps those two comparisons distinct.

For the native generator, its skew part drops out of the norm derivative and the symmetric part has norm $|g|\|Z\|_2/2$. That provides a simple structure-preserving stability estimate via Schur sums. It preserves all signed terms in the two-sided formula. The positive squared error can still exhaust the covariance budget when this stability estimate is used without further correction. [Symmetric and skew generator split](../btz-outgoing-field-recovery-and-meter-bound.md#2026-12-01-round-6-rigorous-e0-and-a_x-and-where-the-witness-theorem-stops)

The correction also works starting at the physical endpoints and the original projected generator. Let $x_j^{\rm ref}$ be the embedded, canonically normalized native base row and $d_j=L_jx_j^{\rm ref}-x_{j+1}^{\rm ref}$. Let $h_j,k_j,\ell_j$ occupy the omitted, retained and omitted sectors, respectively. Initialize $h_0$ and $k_0$ with the corresponding parts of the actual initial-row difference and set $\ell_0=0$. Then use

$$
\begin{aligned}
h_{j+1}&=Q_0(L_jh_j+d_j),\\
k_{j+1}&=P(L_jh_j+L_jk_j+d_j),\\
\ell_{j+1}&=Q_0(L_jk_j+L_j\ell_j).
\end{aligned}
$$

The corrected history $x_j^{\rm ref}+h_j+k_j+\ell_j$ has exact initial data and one remaining defect $PL_j\ell_j$. This follows by adding the three recursions and comparing to the result of applying $L_j$ once. A row error allowance $\epsilon_i$ for a corrected row of norm $n_i$ gives entry radii $(n_i\epsilon_j+\epsilon_i n_j+\epsilon_i\epsilon_j)/2$ for $V$ and $\epsilon_i$ for $T$ when the input quadratures have unit norm. This yields a conditional interval for the signed witness without reconstructing the full quantum state.

Further terms alternate retained and omitted sectors. Each new term follows its own sector and takes the previous term's propagated component as a source. The same addition argument leaves only the final term's coupling to the opposite sector. For an initial defect bound of zero, the recurrence is $b_{j+1}=e^{\Delta t_j\mu_j}b_j+\|r_j^{\rm rem}\|$ with $\mu_j$ any upper bound on the symmetric part of the exact midpoint generator. The golden transformation preserves the signed matrix elements. The smaller numerical allowances come from resolving the alternating visits before taking the residual norm.

## Replay on the frozen compact port

The comparison uses port 30, the archived affine packet, and the same midpoint field mesh at 65 meters and bandwidth 6400 and at 97 meters and bandwidth 12800. It keeps both counter-rotating and norm-preserving couplings. The step ladder $109,218,436$ tests the mechanics at fixed regulators. Each native finite port is canonicalized using its physical bracket at the chosen cutoff. The compressed-step identity instead uses common projected endpoints. Replay code ([source 2](#notebook-source-2))

The direct real Bell read agreed with the native quantum read within $2.8\times10^{-15}$ across both cutoffs and all three step counts. The real transfer defect reconstructed from the two adjoints to within $1.2\times10^{-14}$. The matched quantum success Choi matrices agreed within $6.2\times10^{-16}$ in Frobenius norm. Keeping the original detector when applying the half-tick changed the success Choi matrix by about $0.30$ in that norm. A separate check against the native Wick calculation agreed to $2.3\times10^{-16}$ across 36 noisy real transfer controls with both orientations.

| Midpoint steps | Measured coherent information on the extended system | Largest row allowance after seven corrections | Conditional signed witness lower bound |
| --- | ---: | ---: | ---: |
| 109 | 0.623539 bits | $8.48\times10^{-4}$ | 0.50029 bits |
| 218 | 0.622159 bits | $5.62\times10^{-4}$ | 0.52351 bits |
| 436 | 0.621224 bits | $5.78\times10^{-4}$ | 0.52139 bits |

The last column uses interval arithmetic on the two real matrices, conditional on the row allowances evaluated in binary64 on the stepped system. Six corrections suffice to give positive intervals at all three step counts. In the common-endpoint run at 436 steps, the first two alternating corrections decreased the largest squared-error contribution to the covariance bound from about $0.431$ to under $7.4\times10^{-5}$ including the cross term. The actual finite-cutoff changes in the transfer and covariance entries were at most $2.1\times10^{-10}$ and $4.1\times10^{-10}$ respectively. The separate native calculation has larger time-step drift than cutoff drift on this ladder. Replay data and source hashes ([source 3](#notebook-source-3))

## Carry the estimate to the continuum receiver

The next proof must enclose the last alternating residual on the infinite current and meter representation, the arithmetic and time-step defects of the compared histories, and the collector and packet matching when the field mesh is removed. Those bounds can enter as entry radii on $V$ and $T$. A positive interval then proves the signed rate witness for this compact receiver. This target leaves the full Choi comparison and the other optical ports as separate calculations. [Existing continuum tail inputs and port-specific budgets](../btz-outgoing-field-recovery-and-meter-bound.md#2026-12-01-round-7-integrating-out-the-omitted-field-and-where-btz-stops)

The two-sided pairing is available for JT's compact incident adjoint overlap wherever its forward and backward histories share the same evolution. RST needs the physical wall evolution and the normalized output before a corresponding paired error bound can be applied to a signed diary read. The two-by-two Wick formulas use the independent Gaussian rails of BTZ. JT odd determinant target ([source 4](#notebook-source-4)) · RST pre-cut locality criterion ([source 5](#notebook-source-5))

## Full-space stability for frozen port 30

The infinite operator admits a clock-dependent norm bound from scalar integrals, including all meter modes and either the continuous field or its infinite midpoint lattice. It gives a bound on every intermediate propagator and can therefore weight each source by the growth available after it enters the row equation. Interval certificate ([source 6](#notebook-source-6)) · Replay ([source 7](#notebook-source-7))

Write $h=25/6$ for the existing field mesh, $d=\pi/(2\ell)$ for the meter momentum step, $p_j=h(j+1/2)$, $k_n=dn$, $E_n=\sqrt{\Delta^2+v^2 k_n^2}$, and $c=a_{\rm ap}s/6$ for the aperture parameter at clock speed $s$. Put $B(x)=(\sin x/x)^6$. The kernel $Z$ is the original field-to-meter kernel and the coupling $g$ is outside it. Its two sidebands have moduli bounded by $B(c(p-k_n))+B(c(p+k_n))$, times the original carrier and meter normalization. The zero meter has a single sideband. The real symmetric part of the evolution generator has norm $|g|\|Z\|_{\mathbb C}/2$. In the native complex notation the number-preserving cross blocks are skew adjoints of each other. The other two blocks are conjugate-linear transposes, with the factor $1/2$. This proves the stated logarithmic norm using the full native generator. Generator and archived phase convention ([source 8](#notebook-source-8)) · [Earlier active-part check](../btz-outgoing-field-recovery-and-meter-bound.md#2026-12-01-round-6-rigorous-e0-and-a_x-and-where-the-witness-theorem-stops)

The Fourier support of $B$ is $[-6,6]$. The sinc product is the characteristic function of six independent uniform variables on $[-1,1]$. Their density has value $11/40$ and second derivative $-1/8$ at zero, giving $\int_{\mathbb R}B=I_0=11\pi/20$ and $\int_{\mathbb R}u^2B(u)\,du=I_0(5/11)$. The archive satisfies $6cd<2\pi$ and $6ch<2\pi$ throughout the gate. Consequently Poisson summation exactly replaces the reflected meter and field sums of $B$ and the first two field moments by their integrals. The half-shift in the field mesh changes only vanishing high images.

Use field Schur weights $\sqrt{p_j}$ and meter weights $\sqrt{2E_n}$ for $n>0$, with $\sqrt{\Delta}$ at zero. The reflected field sum for row $n$ is the first absolute moment of $p_j$ about the translated sinc profile. Its signed moment is $k_n I_0/(ch)$. Thus the ratio used in the row bound is
$$
R_n(c)=\frac1{E_n}\left[k_n+
  \frac{2ch}{I_0}\sum_{p_j>0}p_j B(c(p_j+k_n))\right].
$$
The reflected meter column sum is $I_0/(cd)$, with the zero mode counted once. Weighted Schur gives
$$
\frac{|g|}{2}\|Z(t)\|_{\mathbb C}
\le
\frac{|g|\,\mathrm{sw}(t)}2
\frac{6I_0}{a_{\rm ap}}\sqrt{\frac{\Delta}{4\pi d}\sup_n R_n(c)} .
$$
The simpler second-moment bound on $\sup R_n$ is $\max(1/v,\sqrt{5/11}/(c\Delta))$.

For the tighter interval, use $B(cq)\le(cq)^{-6}$ at high $n$. The absolute reflected correction in the square bracket is at most
$$
\frac{1}{10 I_0 c^5 k_n^4}+\frac{4h\,5^5}{6^6 I_0 c^5 k_n^5}.
$$
The integral of $p/(p+k)^6$ is $1/(20k^4)$ and its peak occurs at $p=k/5$. The first high mode $n=6$ has correction $\le87.369$ at the smallest clock speed. Its available room $\sqrt{k_n^2+(\Delta/v)^2}-k_n$ is $\ge145.517$. The ratio of the correction to this room decreases with $k_n$, so all $n\ge6$ have $R_n\le1/v$. For $n\le5$, use $B(u)\le e^{-u^2}+1_{\{u\ge\pi\}}u^{-6}$ for $u\ge0$. On $[0,\pi]$ the exponential bound follows from the sine product. The upper sums use the Gaussian integral and the power-tail integral, with a grid correction from counting points in the interval superlevel sets. The interval code encloses the Gaussian primitive by an even partial sum of its alternating series. The same bounds apply to continuum integrals by dropping the grid correction.

The 1,090 rational clock cells give $\int\mu\le13.677324$, with $\mu$ the upper logarithmic norm, and the direct second-moment envelope gives $14.478764$. The full-space gain is at most $8.710\times10^5$. The appropriate forcing weight for a backward row is the upper exponential integral from the physical evaluation time up to the insertion time. Charging the full gain at every insertion loses the main improvement seen in the port-30 screen. The interval result includes cutoffs of arbitrary size. It supplies the amplification factor in the real Duhamel comparison.

### Bound the isolated omitted propagator and the fixed-field meter extension

For the isolated compression to meters $n\ge65$ and field momenta $p>6400$, pass to real comoving coordinates. The free quadratic form is $\Omega(t)=\operatorname{diag}(E_n,s(t)p)$ in each canonical quadrature. The coupled form is $H=\Omega+V$. Weighted Schur with the same exact sinc sums gives
$$
\|\Omega^{-1/2}V\Omega^{-1/2}\|
\le \rho_0\,\mathrm{sw}(t),
\qquad
\rho_0=\frac{|g|}{E_{65}\sqrt{s_{\min}}}
\frac{6 I_0}{a_{\rm ap}}\sqrt{\frac{\Delta}{4\pi d}}.
$$
For the time derivative of the interaction, the aperture is $B+uB'$. Its square divided by $B$ extends continuously to a nonnegative, bandwidth-six function. With $S=\sin u/u$, it is $25S^6-60S^5\cos u+36S^4\cos^2 u$. The integral is $5\pi/4$, obtained by the same cardinal sinc sums. Cauchy–Schwarz then replaces the $B$ sum by at most $5/\sqrt{11}$ times that sum. If $\kappa=s'/s\ge0$, this proves
$$
\|\Omega^{-1/2}V'\Omega^{-1/2}\|
\le \rho_0|\mathrm{sw}'|+(5/\sqrt{11})\rho_0\,\mathrm{sw}\,\kappa .
$$
The rational Hermite clock has $s'\ge0$ on the gate. The switch has total variation two. Let $D_-=\rho_0(2+(5/\sqrt{11})\log(s_{\max}/s_{\min}))$, $D_+=D_-+\log(s_{\max}/s_{\min})$, and $\Gamma_\pm=D_\pm/(1-\rho_0)$. Differentiating the positive quadratic energy along the symplectic flow bounds propagation in the positive half-energy norm by the endpoint norm conversions and $e^{\Gamma_+/2}$ forwards, or $e^{\Gamma_-/2}$ backwards. Symplectic inversion and the fact that $J$ commutes with $\Omega$ give the opposite half-energy norm bound by duality. Interpolation between the two bounds gives a plain-norm growth factor
$$
\left[\frac{(1+\rho(t))(1+\rho(u))}{(1-\rho(t))(1-\rho(u))}\right]^{1/4}
e^{(\Gamma_++\Gamma_-)/4},
\qquad \rho(t)=\rho_0\,\mathrm{sw}(t).
$$
The interval bounds are $\rho_0<0.111588$, gain $<1.469$ on any subarc, $<1.389$ with one switch endpoint, and $<1.314$ on the whole gate. The proof for finite compressions is uniform and passes to the strongly convergent real flow. In particular the omitted block retains its active terms. This estimate concerns the isolated block, so a proof using it must also bound the cross interaction.

At the original field cutoff $6400$, adding all omitted meters alone costs at most $1.746\times10^{-3}$ in the compact detector's Frobenius row norm, under the archived base and cross-band floating-point model. Indeed the certified integrated cross norm is $b<5.807\times10^{-5}$ in both directions. The base anchored gain is below $2.8701$, so symplectic inversion bounds base subarcs by $M=2.8701^2$. The additional meters have no self-coupling in this comparison. If the maximum exact retained row norm is $V$, the additional meter row is bounded by $bV$ and the changed retained row by $Mb^2V$. Hence $V\le M\|g_{\rm row}\|/(1-Mb^2)$. The final row error is at most $(b+Mb^2)M\|g_{\rm row}\|/(1-Mb^2)$. The collector bound uses Cauchy–Schwarz on the positive-frequency lattice and exact compact-support Parseval formulas for the row profile and its derivative. This prices the meter extension at fixed field cutoff. Removing both regulators also restores resonant meter–field interactions that this comparison leaves out. Archived cross-band certificate ([source 9](#notebook-source-9)) · [Base propagator](../btz-outgoing-field-recovery-and-meter-bound.md#2026-12-01-round-3-the-16384-step-certificate-a-tighter-base-propagator-and-why-a-cut-free-form-fails)

### Replay the two rows at balanced far cuts

The new replay generates the original compact collector Fourier rows on the common midpoint momentum ladder. Its rows match the archived $6400$ calibration within $1.9\times10^{-13}$ in the row norm. All compared paths use the same native generator samples, the same physical clock, and the same collector normalization. At $218$ midpoint steps the $32000$ field cutoff with $163$ meters gives an integrated omitted action up to $4.07\times10^{-8}$ per row within the outer screen, and the rows differ from the $48000$ comparison by at most $6.68\times10^{-9}$ at that same time grid. The response of the approximate history is much smaller at the far boundary than at the archived one. 109-step record ([source 10](#notebook-source-10)) · 218-step record ([source 11](#notebook-source-11)) · Native replay ([source 12](#notebook-source-12))

Beyond the finite outer screen, an action on a prescribed trial row can use explicit column-norm bounds. For a retained meter $k$ and an omitted field tail $p\ge p_0>k$, each sideband is bounded by $(c(p\pm k))^{-6}$. The squared column sum is bounded by its first term plus the integral of $p/(p\pm k)^{12}$. The other direction uses the first term and integral of $(k\pm p)^{-12}$, with the meter normalization bounded at the first omitted index. These enclosures apply to the actual amplitudes of the trial row rather than charging the operator norm on every input. A $218$-step run using the interval clock rate and this separated far action gave a reweighted midpoint total about $6.13\times10^{-4}$ in Frobenius norm at $32000$. The corresponding $25600$ total was about $1.63\times10^{-3}$. The original row allowance is $1.97\times10^{-3}$. The new totals use the sampled numerical trajectory. They leave open the interval enclosure of the row forcing between samples, the time-step defect on the larger history, and the complete witness charge. Certified stability and sampled forcing ([source 13](#notebook-source-13))

At this cut the original terminal collector is bounded independently of the propagated history. The same contour proof as at $6400$, with first omitted midpoint index $7680$, gives $\|Qg\|_F\le1.12205\times10^{-11}$ for the two frozen rows together. Even under the full-space gain this costs less than $9.78\times10^{-6}$. For the exact frozen midpoint product, $G^3=(PGP)^3=0$. On a retained row the second-order step defect is $GQGw+QGPGw$. Charging these terms, with a supplied $10^{-8}$ finite kernel norm error, gives a conditional $2.29\times10^{-3}$ estimate at $218$ steps. The conditional estimate exceeds the target and still excludes both the continuous time defect and the numerical enclosure of the finite collector. Collector contour enclosure ([source 14](#notebook-source-14)) · Frozen midpoint product ([source 15](#notebook-source-15))

### A coupled metric that preserves the crossing terms

There is a second real stability route that keeps the actual cross interaction in the reference Hamiltonian. Let $H_{\rm reg}$ retain the full free, cross, and high–high parts and drop only the base–base interaction. In comoving canonical coordinates the two meter parities put this form into position and momentum blocks $K$ and $N$. If both are positive, the frozen compatible metric is $C=\operatorname{diag}(W,W^{-1})$, where $W=N^{-1/2}(N^{1/2}KN^{1/2})^{1/2}N^{-1/2}$. It satisfies $W N W=K$, so its instantaneous symmetric generator part vanishes. This construction allows both native parity couplings.

Let $M_B$ be the exactly transported base metric. Write $X_B=(M_B-I)\oplus0$, $E=C-I$, and $M=C+X_B$. With $G_{B,\mathrm{int}}$ the omitted base–base interaction of the regularization and $G_{\rm cross}$ the actual cross generator, the full metric defect is
$$
M'+G^{\mathsf T}M+MG
=C'+G_{B,\mathrm{int}}^{\mathsf T}E+E G_{B,\mathrm{int}}
+G_{\rm cross}^{\mathsf T}X_B+X_B G_{\rm cross}.
$$
The base equation and frozen compatibility cancel the other terms. The reference has no base–base perturbation in either positive block. If the high normalized interaction norm is at most $\rho_T<1$ and each normalized cross has norm at most $b_C$, put $\varepsilon=b_C^2/(1-\rho_T)$. Block Schur complements and compression of the positive matrix geometric mean give $(C^{-1})_{BB}\preceq (1-\varepsilon)^{-1/2}I$. The Schur complement of the glued metric is then at least $M_B-[1-\sqrt{1-\varepsilon}]I$.

For a finite cutoff, the exact real integral $C^{-1}=\pi^{-1}\int_{\mathbb R}\operatorname{Sym}(H_{\rm reg}+zJ)^{-1}\,dz$ follows by block inversion. Normalize $H_{\rm reg}=\Omega+V_{\rm reg}$ relative to $\Omega$ and set $\rho=\|\Omega^{-1/2}V_{\rm reg}\Omega^{-1/2}\|<1$. In the resolvent expansion the $n$-th integrated correction has norm at most $\rho^n$. Sandwiching the internal resolvents by $\Omega^{1/2}$ gives contractions. The two outer factors have squared $z$-integrals $\pi$ on unit vectors, which gives the estimate by Cauchy–Schwarz. The tail after order $m$ is bounded by $\rho^{m+1}/(1-\rho)$. This provides a finite-column calculation for the metric products that matter at the actual detector. The normalized time integral of the signed metric defect on the original gate remains open.

### Compress the archived base interaction to 432 real dimensions

The interaction-picture field vectors of all 65 base meters are almost contained in one fixed field space. The support of the complex measure whose Fourier transform is $Z_n(t,p)/\operatorname{car}(p)$ lies in
$$
I=[x_{\rm start}-a_{\rm ap}s_{\max},x_{\rm end}+a_{\rm ap}s_{\max}].
$$
Indeed $\operatorname{sinc}^6(cq)$ is the characteristic function of the translated aperture measure of width $12c$. The meter phase and the two sideband translations multiply this measure by unit phases. Its total variation is bounded by $2s\,\mathrm{sw}\,\mathrm{nrm}_n$. The archived clock gives $|I|<0.053276$. Let $u_0$ be its midpoint, $y=(p-3200)/3200$, and $z=3200(u-u_0)$ for $u\in I$. Then $|z|<85.242$. For $|y|\le1$ the expansion of $e^{izy}$ has terms $J_0(z)$ and $2i^j J_j(z)T_j(y)$. The positive integral representation of $J_j$ implies $|J_j(z)|\le(|z|/2)^j/j!$. The tail after degree 150 is therefore bounded by
$$
2\,\frac{(85.242/2)^{151}}{151!}\,\frac{1}{1-85.242/(2\cdot152)}
<3.9\times10^{-19}.
$$
The fixed field space is spanned by $\operatorname{car}(p)e^{iu_0p}T_j(y)$ for $0\le j\le150$. Multiply the uniform tail by $2|g|s_{\max}(\sum_n\mathrm{nrm}_n^2)^{1/2}\|\operatorname{car}\|_2$ to bound the native generator projection error by $7.5\times10^{-16}$. Both real quadratures of the 151 complex field directions are included, alongside both quadratures of the 65 meters. The estimate applies continuously in time with the exact projection. A floating-point basis or a transported base metric has its own numerical enclosure. This reduction and an independent check of the Schur exponent were derived with the Astra advisor.

## Enclose the continuous port-30 witness

**The original compact receiver has a positive continuum rate on the prescribed BTZ geometry.** Keeping its packet, two collector rows, switch, and optical window fixed, the all-meter and full-field row error against the archived finite witness is below $1.173\times10^{-3}$. The existing threshold is $1.97\times10^{-3}$. After the field mesh and normalization charges, the signed Bell-input coherent information is above $0.2049$ bits per independent use. The numerical enclosure uses the archive's binary64 dot-product and four-ulp elementary-function model, with extended precision for the clock phases. [Joint numerical ledger](../receipts/port30-witness-budget.json) · [Original signed witness and its transfer coefficient](../btz-outgoing-field-recovery-and-meter-bound.md#a-direct-two-observable-bound-for-the-limiting-rate)

### Use a trial history with an enclosed continuous residual

For each frozen detector row put its terminal projection into $P$, with 163 meters and field momentum below $32000$. Propagate an explicit polynomial trial on each of 205 cells of the Hermite clock. In backward local time $y\in[-1,1]$ write
$$
w(y)=w_-+h\sum_{k=0}^{17}d_k\int_{-1}^y P_k(u)\,du,
$$
where $h$ is the cell half-width and $P_k$ is the Legendre polynomial. Projected iteration supplies the stored coefficients $d_k$. Gauss evaluation of the signed residual of this polynomial certifies the history. The polynomial's derivative and the analytic generator enter in the same equation, and the exact terminal and intermediate jump terms enter Duhamel separately.

Let $Q=I-P$, $L=\min(32000,163d)$ with meter momentum step $d$, and $\tau=6\log\varphi/L$. Set
$$
D_{\rm test}=P+Q\sqrt{\frac{1-e^{-\tau D}}{1-\varphi^{-6}}}
$$
with $D$ diagonal in field and meter momenta. All omitted frequencies exceed $L$ and $\|D_{\rm test}r\|\ge\|r\|$ for every residual $r$. This applies the golden Poisson phase integral at order three while keeping the retained residual and its cancellation intact. In particular the golden factor on every omitted mode lies between one and $(1-\varphi^{-6})^{-1/2}$. Let $P_{\rm outer}$ extend the screen through momentum $48000$ and 245 meters. For each cell with later physical endpoint $b$, the interval Schur bound weights the residual by $\exp(\int_{t_s}^b\mu(t)\,dt)$, where $t_s$ is the start of the gate. This assigns each residual the gain available up to the physical evaluation time. Continuous trial and residual evaluator ([source 16](#notebook-source-16))

On the outer screen put $f=D_{\rm test}P_{\rm outer}G w$. Continue the actual cell's Hermite polynomial and switch to the local Bernstein ellipse of radius $\rho=3$. It stays inside $|\operatorname{Re}((t-t_c)/h_{\rm gate})|<1$, where the analytic switch has modulus at most $e$. For the aperture, the compact probability measure of $\operatorname{sinc}^6$ gives $|B(z)|\le e^{6|\operatorname{Im}z|}$. Use the complexification of the real quadrature coordinates. The cosine and sine phase pair at argument $\theta$ has norm $\sqrt{\cosh(2\operatorname{Im}\theta)}\le e^{|\operatorname{Im}\theta|}$, so the two phases cost at most $e^{p|\operatorname{Im}x|}$ and $e^{E_n|\operatorname{Im}t|}$, including in the terms written with conjugation. For the trial, $|P_k(y)|\le \rho^k$ on the ellipse by the integral representation of the Legendre polynomials. These scalar bounds give a computable upper norm $M$ of $f$ on each ellipse.

Take $N=58$ Gauss nodes and let $I_N$ interpolate at those nodes to degree $N-1$. Work in $L^2([-1,1],dy/2)$. The degree-$(N-1)$ Chebyshev truncation $q$ of $f$ has uniform error at most $E=2M\rho^{1-N}/(\rho-1)$. The Gauss rule is exact on squared norms of all vector polynomials of degree at most $N-1$. Thus $\|I_N(f-q)\|_{L^2}\le E$, and $\|f-I_Nf\|_{L^2}\le2E$. The integral of $\|f-w'\|$ on the physical cell is bounded by its length times the square root of the Gauss-weighted squared residual plus the length times $2E$. The derivative is polynomial of degree 17. Its sampling and the signed finite kernel therefore control the error over the entire cell.

For modes outside $P_{\rm outer}$, apply the separate decreasing power-tail bounds to each column. The $L^2$ norm of each component of $w$ in that bound is a Gauss norm of the actual trial polynomial, since the rule integrates its square exactly. Minkowski bounds the weighted sum of these component norms. The infinite sum in the exterior therefore requires neither a phase cutoff in time nor an interpolation assumption at infinite momentum. On the two short endpoint caps the trial is constant and the flat switch gives the direct uniform bound.

### Bound arithmetic and transfer to the fixed rate

The interval audit brackets every Gauss node and verifies the weights and Legendre values used in verification. The finite collector uses interval window samples, an independent FFT with a normwise butterfly error, and the contour bound on Fourier aliases. The resulting finite row errors are below $8.37\times10^{-13}$, within the replay's $3\times10^{-12}$ allowance per row. The independent contour charge covers the additional collector frequencies above $32000$. Arithmetic and collector audit ([source 17](#notebook-source-17)) · Arithmetic replay ([source 18](#notebook-source-18))

For the finite kernel the sinc argument error is at most $10u\,c_{\max}(p_{\max}+k_{\max})$ with binary64 unit roundoff $u$. The characteristic-function derivative obeys $|B'|\le\sqrt2$ by the second moment of the aperture measure. For large real argument it also obeys $|B'(y)|\le12|y|^{-6}$. Weighted Schur applied to $\min(1,(1.6/|y|)^6)$ therefore prices the perturbation by its operator norm. Its area is $12(1.6)/5$, its first absolute moment is $3(1.6)^2/2$, and grid sums have at most one extra term per interval of a superlevel set. The original positive sinc envelope has norm below $174.03\,\mathrm{sw}$ by the simpler moment bound. The wider phase evaluation and the dot-product allowance give a combined retained and omitted-screen error below $4.669\times10^{-10}\,\mathrm{sw}$, within the supplied $5\times10^{-10}\,\mathrm{sw}$. The Legendre-evaluation, coefficient-sum, and stored cell-end jump allowances enter separately. The final positive-sum result is inflated by $1+10^{-9}$.

The entire 205-cell residual calculation gives $8.778\times10^{-4}$ in the two-row Frobenius norm before comparing with the archived time grid. The principal reweighted terms per row are $4.3274\times10^{-4}$ and $2.2552\times10^{-4}$ inside the omitted screen, and $3.1741\times10^{-4}$ and $1.9211\times10^{-4}$ beyond it. The retained residual costs less than $2.75\times10^{-9}$ in Frobenius norm before the separately charged arithmetic. At the endpoint the trial differs from the original 16384-step base rows by $6.127\times10^{-6}$ and $3.106\times10^{-5}$. The archived symmetric base gain gives less than nine on all stepped subarcs. At the smaller original cut a uniform $10^{-8}$ generator and action rounding allowance and the endpoint update rounding cost less than $10^{-6}$ over those subarcs for the two reference rows. The ledger charges $10^{-5}$ for their numerical comparison. It finally adds the archived $3.445\times10^{-6}$ and $2.600\times10^{-4}$ defects through the common exact projected model to use the original 2048-step witness. Full replay and term ledger ([source 19](#notebook-source-19)) · [16384-step and 2048-step bounds](../btz-outgoing-field-recovery-and-meter-bound.md#2026-12-01-round-3-the-16384-step-certificate-a-tighter-base-propagator-and-why-a-cut-free-form-fails)

The exact compact-support commutator removes field spacing from the dynamics. The existing vacuum and packet comparison charges less than $0.063$ bits. The port-30 normalization follows from the original $6400$ contour bounds. Their product bounds the omitted symplectic bracket by $3.0\times10^{-10}$, and the finite normalization and its roundoff give an overall relative bracket charge below $10^{-8}$. The ledger uses the conservative $0.0076$-bit signed bound for rescaling. The remaining source cutoff norm is below $10^{-18}$ by integrating the decreasing packet density above the first omitted cell.

The independent $2048$-step replay matches the original receipt and Bell overlap to $2\times10^{-15}$. Its archived anchored gain bounds stepped subarcs by $12$. With the uniform $10^{-8}$ operator and action allowance, endpoint rounding, and the small initial collector error, the reference row rounding costs less than $2\times10^{-7}$ per row. Each covariance and transfer entry is enclosed at radius $5\times10^{-7}$. The interval quadratic read gives a finite signed lower bound above $0.57097$ bits. The coefficient $252$ charges less than $0.29543$ bits for the continuum row comparison, so the signed result stays above $0.2049$. This verifies positive coherent information for the original compact readout in the continuum optical model. The quantitative Choi fit and the calibrated active-port mixture have separate targets. Independent native endpoint check ([source 20](#notebook-source-20)) · [Mesh and source comparison](../btz-outgoing-field-recovery-and-meter-bound.md#remove-the-field-momentum-mesh-by-compact-support) · Executable rate transfer ([source 21](#notebook-source-21))

## Source references

The research links open public papers or catalog entries for archived code and numerical results. Other paths record the original workspace locations.

- <a id="notebook-source-1"></a>Source 1 · `prime-spf-exploration/2027-03-18/btz-finite-energy-receipt/affine_detector.py`
- <a id="notebook-source-2"></a>Source 2 · [Archive record for btz_golden_receiver_defect.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-10)
- <a id="notebook-source-3"></a>Source 3 · [Archive record for btz-golden-receiver-defect-2026-12-04.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-35)
- <a id="notebook-source-4"></a>Source 4 · [Signed opening residual for the physical JT receiver · Reduce the odd sign to one incident adjoint](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/jt-signed-continuum-action.md#reduce-the-odd-sign-to-one-incident-adjoint)
- <a id="notebook-source-5"></a>Source 5 · [Strong-limit locality for a retarded RST boundary Hamiltonian](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/rst-strong-limit-retarded-locality.md)
- <a id="notebook-source-6"></a>Source 6 · [Archive record for port30-stability-1090.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-74)
- <a id="notebook-source-7"></a>Source 7 · [Archive record for btz_port30_stability.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-18)
- <a id="notebook-source-8"></a>Source 8 · [Archive record for btz_row_defect_certificate.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-21)
- <a id="notebook-source-9"></a>Source 9 · [Archive record for r6-ax.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-76)
- <a id="notebook-source-10"></a>Source 10 · [Archive record for port30-far-tail-109.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-69)
- <a id="notebook-source-11"></a>Source 11 · [Archive record for port30-far-tail-218.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-72)
- <a id="notebook-source-12"></a>Source 12 · [Archive record for btz_port30_far_tail.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-17)
- <a id="notebook-source-13"></a>Source 13 · [Archive record for port30-far-tail-218-halo.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-70)
- <a id="notebook-source-14"></a>Source 14 · [Archive record for port30-collector-from-32000.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-67)
- <a id="notebook-source-15"></a>Source 15 · [Archive record for port30-far-tail-218-midpoint.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-71)
- <a id="notebook-source-16"></a>Source 16 · [Archive record for btz_port30_continuous_defect.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-16)
- <a id="notebook-source-17"></a>Source 17 · [Archive record for port30-arithmetic.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-66)
- <a id="notebook-source-18"></a>Source 18 · [Archive record for btz_port30_arithmetic_check.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-15)
- <a id="notebook-source-19"></a>Source 19 · [Archive record for port30-continuous.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-68)
- <a id="notebook-source-20"></a>Source 20 · [Archive record for port30-finite-witness.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-73)
- <a id="notebook-source-21"></a>Source 21 · [Archive record for btz_port30_witness_budget.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-19)
