# What additional measurements buy an infrared-first search

Let $N$ be the total number of independent, equally informative observing blocks in a given band or test. If you already have one block and add $k$ comparable blocks, use $N=1+k$. A block is one independent measurement with a known noise model. The published AllWISE and Legacy Surveys catalog rows can already combine several exposures, so their quoted signal-to-noise ratios cannot be used as single-exposure baselines. These are mathematical forecasts under the conditions below. The [catalog check](README.md) measures one source and supplies no survey-wide completeness estimate or exposure forecast.

| Change | Expected improvement under the stated model |
| --- | --- |
| Remove the Gaia match requirement while keeping the infrared cuts fixed | Recover every detectable infrared source the Gaia requirement would have excluded. If 70% of infrared-detectable targets match Gaia, the yield for that class rises by a factor of $1/0.70\approx1.43$. |
| Combine $N$ independent, equally sensitive images | Flux uncertainty falls by $1/\sqrt N$ and the limiting magnitude improves by $1.25\log_{10}N$. Four blocks give about 0.75 mag and sixteen give about 1.51 mag. |
| Improve the positions used in catalog matching | With a fixed true-match recovery rate, a smaller positional error gives a smaller search area. Chance matches fall approximately as $1/N$ when the reducible astrometric variance dominates and the field is sparse. |
| Add a band, spatial resolution, or a spectrum that separates two viable explanations | In a simple Gaussian comparison, the model separation grows as $\sqrt N$ times the separation in one block. A measurement shared exactly by both models gives the same record at every $N$. |
| Estimate recovery with $M$ independent injections in one bin | Worst-case standard error is $1/(2\sqrt M)$. A conservative 95% bound of ±5 percentage points requires 738 injections per bin. |

## 1. Selection completeness and what an injection measures

Fix a true source class $H$ and a survey footprint. Let $I$ mean the source passes the infrared detection and selection cuts. Let $G$ mean it has a usable Gaia counterpart. A Gaia-gated search has completeness $\Pr(I\cap G\mid H)$. The same infrared cuts with Gaia used only in follow-up give completeness $\Pr(I\mid H)$. Since $I$ is the disjoint union of $I\cap G$ and $I\cap G^c$,

$$
\Pr(I\mid H)-\Pr(I\cap G\mid H)=\Pr(I\cap G^c\mid H).
$$

If the original completeness is positive, then

$$
\frac{\Pr(I\mid H)}{\Pr(I\cap G\mid H)}
=\frac{1}{\Pr(G\mid I,H)}.
$$

This proves the yield gain at fixed infrared cuts on the same footprint. Apply the identity separately to simulated waste-heat sources and to ordinary populations such as Hot DOGs. Both can gain entries, so the gain in completeness alone leaves the purity of the sample undetermined.

To measure the gain, replay both selection rules on the **same** injections. For injection $j$, set $D_j=\mathbf 1\{I_j\cap G_j^c\}$. If the $M$ injections are independent draws from one stated parameter bin, $D_j$ is Bernoulli with some probability $p$, and the measured gain $\widehat p=M^{-1}\sum_jD_j$ satisfies

$$
\mathbb E[\widehat p]=p,\qquad
\operatorname{Var}(\widehat p)=\frac{p(1-p)}{M}\le\frac{1}{4M}.
$$

For a finite-sample guarantee, let $g(t)=\log\mathbb E[\exp(t(D_j-p))]$. We have $g(0)=g'(0)=0$, and $g''(t)$ is the variance of a Bernoulli under exponential reweighting, so $g''(t)\le1/4$. Integrating twice gives $g(t)\le t^2/8$. Markov’s inequality and independence bound the upper tail of $\widehat p-p$ by $\exp[-M(t\epsilon-t^2/8)]$ for $t>0$. Taking $t=4\epsilon$ and applying the same argument to the lower tail yields

$$
\Pr(|\widehat p-p|\ge\epsilon)\le 2e^{-2M\epsilon^2}.
$$

For $\epsilon=0.05$ and failure probability at most $0.05$, this gives $M\ge\left\lceil\log(40)/(2\cdot0.05^2)\right\rceil=738$. Use separate parameter bins for flux, color, and crowding as needed. If injections share structured background or otherwise depend on each other, the independent-draw calculation needs to be calibrated at the field level. [Hoeffding’s inequality](https://doi.org/10.1080/01621459.1963.10500830)

## 2. Imaging depth and blends

At a fixed candidate position, write the background-subtracted pixels in block $i$ as $y_i=F p_i+\varepsilon_i$, where $F$ is the source flux, $p_i$ is its known point-spread function in calibrated units, and the independent noise has covariance $C_i$ and mean zero. Let $J_N=\sum_i p_i^{\mathsf T}C_i^{-1}p_i$. Minimizing the sum of squared residuals weighted by $C_i^{-1}$ gives

$$
\widehat F=\frac{\sum_i p_i^{\mathsf T}C_i^{-1}y_i}{J_N},
\qquad
\operatorname{Var}(\widehat F)=\frac{1}{J_N}.
$$

For the variance, each term in the numerator has variance $p_i^{\mathsf T}C_i^{-1}p_i$, and independence makes those variances add. If every block supplies information $J_1$, then $J_N=NJ_1$, so the flux uncertainty divides by $\sqrt N$. At a fixed signal-to-noise threshold, the limiting flux does the same. Since $m=-2.5\log_{10}F+\mathrm{constant}$,

$$
\Delta m=2.5\log_{10}\sqrt N=1.25\log_{10}N.
$$

In this regime, the minimum number of equivalent blocks for a depth gain $\Delta m$ is $\lceil 10^{0.8\Delta m}\rceil$. One magnitude takes seven blocks. Two take forty. A common calibration error with variance $\sigma_{\rm sys}^2$ instead gives $\operatorname{Var}(\widehat F)=\sigma_1^2/N+\sigma_{\rm sys}^2$ in the additive-error model, so the gain eventually levels off. [Optimal profile extraction](https://doi.org/10.1086/131801)

A blend introduces another flux. For one exposure after whitening the pixels, write the mean as $Fa+Gb$ for target and neighbor profiles $a,b$, with identity noise covariance. Projecting perpendicular to $b$ removes the unknown $G$. The squared length of the remaining target profile is

$$
J_{\rm blend}
=\|a\|^2-\frac{(a^{\mathsf T}b)^2}{\|b\|^2}
=\|a\|^2(1-\kappa^2),
\qquad
\kappa=\frac{a^{\mathsf T}b}{\|a\|\,\|b\|}.
$$

Repeating the same geometry multiplies this information by $N$. If the profiles are proportional, $J_{\rm blend}=0$ for every $N$. A sharper image can reduce $|\kappa|$ by separating the two profiles. This is why deeper forced photometry and higher spatial resolution answer different questions.

## 3. How often a positional match happens by chance

Approximate the offset of a true counterpart on the tangent plane by a centered Gaussian with variance $s_N^2$ in each coordinate. Then the squared angular offset divided by $s_N^2$ has a chi-squared distribution with two degrees of freedom. A radius $r_q$ that contains fraction $q$ of true matches therefore obeys

$$
q=1-e^{-r_q^2/(2s_N^2)},
\qquad
r_q^2=-2s_N^2\log(1-q).
$$

If unrelated counterparts are locally a homogeneous Poisson population with surface density $\rho$ per square arcsecond, the number in a circular search of radius $r_q$ is Poisson with mean $\rho\pi r_q^2$. The probability of at least one chance candidate is

$$
P_{\rm chance}=1-e^{-\rho\pi r_q^2}.
$$

For small $\rho\pi r_q^2$, this is approximately $\rho\pi r_q^2$, which is proportional to $s_N^2$ at fixed $q$. If $s_N^2=s_{\rm fixed}^2+s_{\rm reducible}^2/N$, the rate falls roughly as $1/N$ while the reducible contribution dominates and approaches a floor as the fixed term takes over. A posterior probability for the specific radio match would also require an association prior and a model for the local counterpart population. Use shifted positions in comparable parts of the footprint to estimate the chance rate in the actual catalogs. [Probabilistic astronomical cross-identification](https://arxiv.org/abs/0707.1611)

## 4. Which observation separates the explanations?

Take two fixed predictions $\mu_0,\mu_1$ for a new measurement, with a common positive-definite Gaussian noise covariance $C$. Define the one-block squared separation by $d^2=(\mu_1-\mu_0)^{\mathsf T}C^{-1}(\mu_1-\mu_0)$. For $N$ independent repeats, the log-likelihood ratio is

$$
L_N=\sum_{i=1}^N(\mu_1-\mu_0)^{\mathsf T}C^{-1}
\left(y_i-\frac{\mu_0+\mu_1}{2}\right).
$$

Each summand has variance $d^2$. Its mean under model 1 is $d^2/2$ and under model 0 is $-d^2/2$. Thus $L_N$ has means $\pm Nd^2/2$ and variance $Nd^2$. With equal prior probabilities and equal error costs, choose model 1 when $L_N>0$. For $d>0$, the probability of error under either model is

$$
P_{\rm error}=\Phi\!\left(-\frac{\sqrt N\,d}{2}\right),
$$

where $\Phi$ is the standard normal cumulative distribution. For example, if one block has $d=1$, eleven comparable blocks give an error below 5% for this specific two-prediction comparison. This calculation applies to fixed predictions. In a search with nuisance parameters, refit both families to the old data and check whether a close rival can also fit the proposed new observation before using the forecast.

There is an exact example of a zero separation. For a pure blackbody with free amplitude, the observed continuum of a redshifted source has shape $A B_{(1+z)\nu}(T)$. Planck’s law gives

$$
B_{(1+z)\nu}(T)
= (1+z)^3
\frac{2h\nu^3/c^2}{\exp\!\left(h\nu/[k_{\rm B}(T/(1+z))]\right)-1}
= (1+z)^3 B_\nu\!\left(\frac{T}{1+z}\right).
$$

Absorb $(1+z)^3$ into the free amplitude. Every pair $(T,z)$ with the same $T/(1+z)$ gives the same continuum shape and can give the same fluxes in every band. Repeating that measurement establishes the observed color temperature more precisely while leaving the redshift ambiguity intact. Sufficiently resolved spectral features with identified rest wavelengths supply an independent read. This is a useful reason to choose spectroscopy for an infrared candidate whose continuum admits both explanations. [Dust temperature and redshift](https://arxiv.org/abs/astro-ph/0209450) · [Observation fibers](../../../math/hidden-information/mathematics-of-hidden-information.md#1-observation-recovery-and-evidence)
