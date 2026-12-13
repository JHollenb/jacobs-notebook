# Rich vacuum families for Problem 5 of Panagiotopoulos–Sparling–Christodoulou

The Physics Commons registration request includes this proof. [Problem 5 registration](https://github.com/OpenRSI-Foundation/physics-commons/issues/695)

## Abstract

Panagiotopoulos, Sparling and Christodoulou call a family of spacetimes on $\mathbb R^4$ rich if a generically ergodic Polish group action Borel-reduces to isometry on the family, and their Problem 5 asks which of four natural families are rich. We give two answers. First, read literally, the vacuum asymptotically flat family is rich for an elementary reason: removing from Minkowski space a bumpy future region, whose bumps are laid out along the orbit of a boost of rapidity $2\ln\varphi$, gives globally hyperbolic flat spacetimes with exactly flat Cauchy data that encode a binary sequence up to shift. So the question has content only if maximality or inextendibility is required. Second, for $\Lambda<0$ and $\Lambda>0$ we give explicit vacuum families that are rich and whose members are inextendible: Siklos waves in anti-de Sitter space, which are $C^2$-inextendible, with the tidal invariant along the incomplete geodesics obeying $T\tau^4\to1800/2401$; and Kundt waves in de Sitter space, which are $C^3$-inextendible and hence smooth-inextendible. $C^2$-inextendibility of the Kundt members is proved for every exit except one class of geodesics, which remains open. Global hyperbolicity is not addressed for the $\Lambda\neq0$ families.

## Problem

Let $\operatorname{Ein}(M)$ be "the collection of all smooth spacetimes supported on a smooth manifold $M$", with the $C^\infty$ compact-open topology, and write $g\simeq_{\rm diff}\tilde g$ if there is a diffeomorphism $\phi$ of $M$ with $\phi^*\tilde g=g$ [PSC23]. A Polish $G$-space $G\curvearrowright X$ is generically ergodic if some orbit is dense and every orbit is meager. In [PSC23]: "A family $\mathcal S$ of spacetimes is called rich, if there exists a generically ergodic Polish $G$-space $G\curvearrowright X$ together with a Borel reduction" from $(X,\simeq_G)$ to $(\mathcal S,\simeq_{\rm diff})$, that is, a Borel map $r:X\to\mathcal S$ with $x\simeq_Gx'\iff r(x)\simeq_{\rm diff}r(x')$. They prove that rich families admit no complete Borel observable with values in a Polish space, and that the vacuum solutions on $\mathbb R^4$ form a rich family (their Theorem 3). They then write [PSC23]:

> Consider for example the collections AF, DCD, VS$_+$, VS$_-$ of all spacetimes on $\mathbb R^4$ which are asymptotically flat, maximal globally hyperbolic developments of a Cauchy data set, and Λ-vacuum solutions with positive or negative cosmological constant Λ, respectively. […] **Problem 5.** Which of the families above are rich?

Asymptotic flatness is not defined there, and maximality is imposed explicitly only on DCD. This note treats AF (with the vacuum equation), VS$_-$ and VS$_+$. It does not treat DCD.

## Main result

Throughout, $X=\{0,1\}^{\mathbb Z}$ with the product topology and the shift $(k\cdot\alpha)_n=\alpha_{n-k}$. This action is generically ergodic: a sequence containing every finite word has a dense orbit, and every orbit is countable, hence meager in the perfect space $X$. So to prove that a family is rich it suffices to give a Borel map $\alpha\mapsto g_\alpha$ into it with $g_\alpha\simeq_{\rm diff}g_\beta\iff\beta=k\cdot\alpha$ for some $k\in\mathbb Z$.

**Theorem 1 (literal AF is rich).** There is $\epsilon>0$ and a continuous map $\alpha\mapsto g_\alpha$ from $X$ to $\operatorname{Ein}(\mathbb R^4)$ such that every $g_\alpha$ is flat (hence vacuum), globally hyperbolic, has a Cauchy surface with induced data exactly $(\mathbb R^3,\delta,0)$, and is isometric to an open subset $U_\alpha$ of Minkowski space containing $\mathbb R^4\setminus I^+(0)$ (a Minkowskian neighbourhood of spatial infinity and of all of past null infinity); and $g_\alpha\simeq_{\rm diff}g_\beta$ if and only if $\beta$ is a shift of $\alpha$. Consequently the vacuum AF family is rich under any definition of asymptotic flatness that these spacetimes satisfy. The members are extendible (into Minkowski space) and lose future null infinity at retarded times $u>0$.

**Theorem 2 (inextendible $\Lambda$-vacua).**

1. ($\Lambda=-3/\ell^2<0$.) There is a continuous map $\alpha\mapsto g^-_\alpha$ from $X$ to Lorentzian metrics on $\mathbb R^4$ with $\operatorname{Ric}=\Lambda g$, all with the same $\Lambda$, such that $g^-_\alpha\simeq_{\rm diff}g^-_\beta$ iff $\beta$ is a shift of $\alpha$, and every $g^-_\alpha$ is $C^2$-inextendible. Along every timelike geodesic that leaves along $\{y=0\}$, the tidal invariant $T$ (defined below) and the remaining proper time $\tau$ satisfy $T\tau^4\to1800/2401$.
2. ($\Lambda>0$.) There is a continuous map $\alpha\mapsto g^+_\alpha$ with the same properties, except that every $g^+_\alpha$ is $C^3$-inextendible, hence smooth-inextendible. Every incomplete timelike geodesic along which the tidal invariant stays bounded belongs to the class (2b-ii) described in Lemma 13; $C^2$-inextendibility would follow if that class were excluded.

Hence VS$_-$ and VS$_+$ are rich, also under the reading "smooth-inextendible $\Lambda$-vacua on $\mathbb R^4$".

## Setup and notation

**Extensions.** Following Sbierski [Sb15, Def. 2.15], a $C^k$-extension of a spacetime $(M,g)$ is an isometric embedding $\iota:M\to\tilde M$ onto a proper open subset of a Lorentzian manifold whose metric $\tilde g$ is $C^k$. $(M,g)$ is $C^k$-inextendible if none exists. By [Sb15, Lemma 2.17], if an extension exists there is a timelike curve $\tilde\gamma:[0,1]\to\tilde M$ with $\tilde\gamma([0,1))\subset\iota(M)$ and $\tilde\gamma(1)\notin\iota(M)$.

**Tide.** For a metric $g$ with Weyl tensor $C$ put $\mathcal Q[g]_{abcd}=C_{aebf}C_c{}^e{}_d{}^f$. It is natural: $\phi^*\mathcal Q[g]=\mathcal Q[\phi^*g]$. For a unit timelike vector $w$, the tide is $T(w)=\mathcal Q(w,w,w,w)$; in an orthonormal frame with $e_0=w$ it equals $\sum_{ij}E_{ij}^2$ with $E_{ij}=C(e_i,w,e_j,w)$, so $T\ge0$.

**Golden ratio.** $\varphi=(1+\sqrt5)/2$. $L_n$ and $F_n$ are the Lucas and Fibonacci numbers.

**Coding profile.** Let $\rho(t)=\exp(1-1/(1-(4t-1)^2))$ for $0<t<\tfrac12$ and $\rho=0$ otherwise. It is smooth, and on $(0,\tfrac12)$ we have $\rho'/\rho=-(4t-1)/(8t^2(1-2t)^2)$, so its unique maximum is $\rho(\tfrac14)=1$. Put

$$W_\alpha(u)=1+\sum_{n\in\mathbb Z}\bigl[3\rho(2(u-n))+(1+\alpha_n)\rho(u-n-\tfrac12)\bigr] .$$

The clock bump lives on $(n,n+\tfrac14)$ and the data bump on $(n+\tfrac12,n+1)$. So $W_\alpha\ge1$; $W_\alpha=4$ exactly on $\mathbb Z+\tfrac18$; $W_\alpha(n+\tfrac34)=2+\alpha_n$; $W_\alpha=1$ on $\mathbb Z+\tfrac12$; $W_\alpha\le3$ off $\bigcup_n(n,n+\tfrac14)$; $W_{k\cdot\alpha}(u)=W_\alpha(u-k)$; and on $[-N,N]$, $W_\alpha$ depends only on $\alpha_n$ with $|n|\le N+1$.

## Proof

### Part A: Theorem 1

**Construction.** On $I^+(0)$ in Minkowski space $(\mathbb R^4,\eta)$ let $\tau=\sqrt{t^2-|\mathbf x|^2}$ and $\hat q=q/\tau\in\mathbb H^3$, the unit hyperboloid. Let $\Lambda_0$ be the boost in the $(t,x^1)$ plane with rapidity $s_0=2\ln\varphi$; then $\cosh s_0=\tfrac32$, $\sinh s_0=\tfrac{\sqrt5}2$, $\tanh s_0=\sqrt5/3$. It translates $\mathbb H^3$ by $s_0$ along the geodesic $\gamma_0=\mathbb H^3\cap\{x^2=x^3=0\}$. Its matrix in the $(t,x^1)$ plane has trace $3$ and determinant $1$, so it is conjugate to $C=\begin{pmatrix}2&1\\1&1\end{pmatrix}$, which preserves $x^2-xy-y^2$ and has eigenvalues $\varphi^{\pm2}$; the orbit of $(1,0)$ is $\Lambda_0^n(1,0)=(\cosh ns_0,\sinh ns_0)=(L_{2n}/2,\sqrt5F_{2n}/2)$. (Any rapidity $s_0>0$ would do; this one makes the clock the golden map.) Let $\psi(r)=\exp(1-1/(1-(r/r_0)^2))$ for $r<r_0$ and $\psi=0$ otherwise, a smooth function of $r^2$ with unique maximum $\psi(0)=1$ and $\psi>0$ on $[0,r_0)$. Let $c=\gamma_0(0)$ (clock), $c'=\gamma_0(5s_0/8)$ (data), and let the marker $m$ lie at small distance $\delta_m$ from $\gamma_0(s_0/4)$ along the geodesic of the totally geodesic plane $\{x^3=0\}$ orthogonal to $\gamma_0$. Choose $r_0$ so that all balls $B(\Lambda_0^nc,r_0)$, $B(\Lambda_0^nc',r_0)$, $B(\Lambda_0^nm,r_0)$ are pairwise disjoint, and put

$$b_\alpha(\xi)=\sum_n\bigl[3\psi(d(\xi,\Lambda_0^nc))+(1+\alpha_n)\psi(d(\xi,\Lambda_0^nc'))+5\psi(d(\xi,\Lambda_0^nm))\bigr],\qquad\xi\in\mathbb H^3,$$

$$C_\alpha=\{q\in I^+(0):\tau(q)\ge1+\epsilon\,b_\alpha(\hat q)\},\qquad U_\alpha=\mathbb R^4\setminus C_\alpha .$$

**Step 1 (causal structure).** In Milne form $\eta=-d\tau^2+\tau^2h_{\mathbb H^3}$ put $\Phi=\tau-1-\epsilon b_\alpha$. For a future causal vector $X=a\partial_\tau+w$ (so $a>0$ and $\tau|w|_h\le a$), $d\Phi(X)\ge a(1-\epsilon|db_\alpha|_h/\tau)$. The bumps are disjoint, so $|db_\alpha|_h\le5\sup|\psi'|$. Take $\epsilon<1/(5\sup|\psi'|)$. Then $\Phi$ strictly increases along future causal curves in $\{\tau\ge1\}$. Hence $C_\alpha\subset\{\tau\ge1\}\subset\{t\ge1\}$ is closed with $J^+(C_\alpha)\subset C_\alpha$, $U_\alpha$ is open with $J^-(U_\alpha)\subset U_\alpha$, and $\partial C_\alpha=\{\Phi=0\}$ is a smooth spacelike hypersurface ($d\Phi$ is timelike there).

**Step 2 (global hyperbolicity).** Let $\Sigma=\{t=-1\}\subset U_\alpha$. A past-inextendible causal curve in $U_\alpha$ is past-inextendible in $\mathbb R^4$, since a past endpoint would lie in $J^-(U_\alpha)\subset U_\alpha$; so $t\to-\infty$ along it. A future-inextendible causal curve in $U_\alpha$ cannot stay in $\{t<-1\}$: otherwise it would be future-inextendible in $\mathbb R^4$ (an endpoint would lie in $\{t\le-1\}\subset U_\alpha$), contradicting $t\to\infty$. Since $t$ is strictly increasing on causal curves, every inextendible causal curve in $U_\alpha$ meets $\Sigma$ exactly once. So $\Sigma$ is a Cauchy surface, with induced data $(\mathbb R^3,\delta,0)$.

**Step 3 (topology).** On each line $\{\mathbf x={\rm const}\}$, $\Phi<0$ just above $t=|\mathbf x|$, $\Phi\to\infty$ as $t\to\infty$, and $\partial_t\Phi>0$ wherever $\Phi\ge0$ (Step 1, as $\partial_t$ is future timelike). So the line meets $U_\alpha$ in $(-\infty,T_\alpha(\mathbf x))$, with $T_\alpha$ smooth by the implicit function theorem. The map $\Psi_\alpha(s,\mathbf x)=(T_\alpha(\mathbf x)-e^{-s},\mathbf x)$ is a diffeomorphism $\mathbb R^4\to U_\alpha$. Put $g_\alpha=\Psi_\alpha^*\eta$. Then $g_\alpha\simeq_{\rm diff}g_\beta$ iff $(U_\alpha,\eta)$ and $(U_\beta,\eta)$ are isometric.

**Step 4 (continuity).** For $\mathbf x$ in a compact set, $T_\alpha(\mathbf x)$ depends on $b_\alpha$ only on a compact subset of $\mathbb H^3$, which meets finitely many bumps because $\Lambda_0^nc$ leaves every compact set. So $\alpha\mapsto g_\alpha$ restricted to any compact set is locally constant on cylinder sets, hence continuous into $\operatorname{Ein}(\mathbb R^4)$.

**Step 5 (shift gives isometry).** $b_{k\cdot\alpha}=b_\alpha\circ\Lambda_0^{-k}$, so $\Lambda_0^k(C_\alpha)=C_{k\cdot\alpha}$ and $\Lambda_0^k$ is an isometry $U_\alpha\to U_{k\cdot\alpha}$.

**Step 6 (isometry gives shift).** Let $f:(U_\alpha,\eta)\to(U_\beta,\eta)$ be an isometry.

- (a) An isometry between connected open subsets of Minkowski space is determined by its 1-jet at one point and is locally affine, so it is the restriction of a Poincaré map $P$ [On83, Ch. 3]. Hence $P(C_\alpha)=C_\beta$.
- (b) $P$ is orthochronous: otherwise $C_\beta$ would be both a future set and a past set, and the only nonempty such subset of Minkowski space is $\mathbb R^4$.
- (c) $P$ fixes the origin. Let $A_\alpha$ be the interior, in $\partial C_\alpha$, of the set where the shape operator for the future unit normal $N$ is the identity. On a component of $A_\alpha$, $\nabla_XN=X$, so $q-N$ is constant and the component lies in a unit hyperboloid with that centre. The set $H^0_\alpha=\mathbb H^3$ minus the closed bump balls is open, connected and unbounded, lies in $\partial C_\alpha$, and has centre $0$. The component of $A_\alpha$ containing it is exactly $H^0_\alpha$: a connected neighbourhood of a point of a bump sphere would meet the open ball, where $\tau=1+\epsilon\psi>1$ is not on the hyperboloid centred at $0$. Every other component lies in one bump region, so it is bounded. $P$ preserves future normals and shape operators and maps unbounded components to unbounded components, so $P(H^0_\alpha)=H^0_\beta$. A piece of a unit hyperboloid determines its centre, so $P(0)=0$ and $P\in O^+(1,3)$.
- (d) $P$ commutes with $\tau$ and with $q\mapsto\hat q$, so $b_\beta\circ P=b_\alpha$ on $\mathbb H^3$.
- (e) The bump centres are the local maxima of $b$ with positive value, with values $3$ (clock), $5$ (marker) or $1+\alpha_n\in\{1,2\}$ (data). So $P$ maps clock centres to clock centres. These all lie on $\gamma_0$, and a geodesic is determined by two of its points, so $P$ preserves $\gamma_0$ and acts on it by $t\mapsto\pm t+ks_0$. A reflection would send the data centres at $(n+\tfrac58)s_0$ to points with fractional part $\tfrac38$, which are not data centres. So $P$ translates $\gamma_0$ by $ks_0$.
- (f) $R=\Lambda_0^{-k}P$ fixes $\gamma_0$ pointwise, hence fixes the $(t,x^1)$ plane pointwise and acts by $O(2)$ on the $(x^2,x^3)$ plane, and it maps markers to markers while preserving the orthogonal projection to $\gamma_0$. So $Rm=m$, and $R$ is the identity or the reflection $x^3\mapsto-x^3$, which fixes every centre (all centres lie in $\{x^3=0\}$).
- (g) So $P$ acts on centres as $\Lambda_0^k$, and $b_\beta(\Lambda_0^{n+k}c')=b_\alpha(\Lambda_0^nc')$ gives $\beta_{n+k}=\alpha_n$, that is, $\beta=k\cdot\alpha$. ∎

### Part B: the $\Lambda<0$ family

**Construction.** On $M_-=\mathbb R_u\times\mathbb R_v\times(0,\infty)_x\times\mathbb R_y$ let

$$g_\alpha=\frac{\ell^2}{x^2}\bigl(-2\,du\,dv-H_\alpha\,du^2+dx^2+dy^2\bigr),\qquad H_\alpha=x^3\bigl(-1+W_\alpha(u)(y^2-x^2/5)\bigr),$$

and $g^-_\alpha=\Psi_-^*g_\alpha$ with $\Psi_-(u,v,\xi,y)=(u,v,e^\xi,y)$. These are Siklos waves, introduced by Siklos in 1985 and interpreted as exact gravitational waves in anti-de Sitter space by Podolský [Po98], where the original reference is given. The $(u,v)$ block has determinant $-\ell^4/x^4$, so $g_\alpha$ is Lorentzian.

**Lemma 1 (field equation and tide; symbolic).** For any function $H(u,x,y)$, the metric above satisfies $\operatorname{Ric}-\Lambda g=\tfrac12(H_{xx}+H_{yy}-2H_x/x)\,du^2$ with $\Lambda=-3/\ell^2$. For $H_\alpha$ (with $W$ an arbitrary function of $u$) this vanishes, and $\mathcal Q[g_\alpha]=K_\alpha\,du^4$ with

$$K_\alpha=\tfrac92x^2\,|W_\alpha(u)z^2-1|^2,\qquad z=y+ix,\qquad |Wz^2-1|^2=(W|z|^2-1)^2+4Wx^2 .$$

In particular $K_\alpha>0$ everywhere. (Checked symbolically; see Checks. The identity is elementary: both sides equal $W^2|z|^4+2W(x^2-y^2)+1$.)

**Lemma 2 (profile rigidity).** If $W_\alpha(u)=\kappa W_\beta(au+b)$ for all $u$, with $\kappa>0$, $a\neq0$, then $\kappa=1$, $a=1$, $b\in\mathbb Z$ and $\beta=b\cdot\alpha$.

*Proof.* $\inf W=1$ for both, so $\kappa=1$. The set $\{W=4\}=\mathbb Z+\tfrac18$ is mapped onto itself by $u\mapsto au+b$, so $|a|=1$. If $a=-1$, then $b\in\mathbb Z+\tfrac14$ and $n+\tfrac34\mapsto-n-\tfrac34+b\in\mathbb Z+\tfrac12$, where $W_\beta=1$, while $W_\alpha(n+\tfrac34)\ge2$. So $a=1$, $b\in\mathbb Z$, and evaluating at $n+\tfrac34$ gives $\alpha_n=\beta_{n+b}$. ∎

**Lemma 3 (rigidity of the Siklos family).** If $\phi:M_-\to M_-$ is a diffeomorphism with $\phi^*g_\beta=g_\alpha$, then $\beta$ is a shift of $\alpha$.

*Proof.* Write $\tilde u,\tilde v,\tilde x,\tilde y$ for the target coordinates.

*Step 1.* By naturality and Lemma 1, $(K_\beta\circ\phi)\,(d(\tilde u\circ\phi))^{\otimes4}=K_\alpha\,du^{\otimes4}$ with both $K$'s positive. If $\omega^{\otimes4}=c\,du^{\otimes4}$ with $c>0$, then $\omega$ vanishes on $\ker du$, so $\omega=\lambda\,du$. Hence $\tilde u\circ\phi$ is locally a function of $u$; the level sets $\{u=u_0\}$ are connected, so $\tilde u\circ\phi=F(u)$ with $F'\neq0$, and $F$ is a diffeomorphism of $\mathbb R$. Also $F'^4\,K_\beta\circ\phi=K_\alpha$. Call this $(\star)$.

*Step 2.* On $N_u=\{u={\rm const}\}$ the metric restricts to $\ell^2(dx^2+dy^2)/x^2$, with kernel $\partial_v$. $\phi$ maps $N_u$ onto $N_{F(u)}$ isometrically, hence kernel lines to kernel lines, so $(\tilde x,\tilde y)\circ\phi=M_u(x,y)$ does not depend on $v$, and $M_u$ is a bijective local isometry, hence an isometry, of the hyperbolic plane $(\{x>0\},\ell^2|dz|^2/x^2)$: $z\mapsto(pz+q)/(rz+s)$ or $z\mapsto(-p\bar z+q)/(-r\bar z+s)$ with real $p,q,r,s$, $ps-qr=1$.

*Step 3.* Fix $u$ and suppose $r\neq0$. Along $z=it$, $t\to\infty$, the right side of $(\star)$ grows like $\tfrac92W_\alpha^2t^6$, while $\tilde z\to\pm p/r\in\mathbb R$, so $\operatorname{Im}\tilde z\to0$ with $|W_\beta\tilde z^2-1|$ bounded and the left side tends to $0$. So $r=0$, and $M_u(z)=Az+B$ or $-A\bar z+B$ with $A>0$, $B\in\mathbb R$. Then $(\star)$ reads $|W_\alpha z^2-1|=F'^2A\,|W_\beta(Az+B)^2-1|$ on an open set (conjugation preserves the modulus since $W,A,B$ are real). Two polynomials with equal modulus on an open set differ by a unimodular constant. Comparing coefficients: $z^1$ gives $B=0$; $z^0$ gives $F'^2A=1$; $z^2$ gives $W_\alpha(u)=A^2W_\beta(F(u))$. So $\tilde x=Ax$, $\tilde y=\sigma Ay$ with $A=F'^{-2}$ and $\sigma=\pm1$ constant.

*Step 4.* Write $\tilde v\circ\phi=V(u,v,x,y)$. Multiplying $\phi^*g_\beta$ and $g_\alpha$ by $x^2/\ell^2$, $\phi^*g_\beta$ becomes $A^{-2}\bigl[-2F'du\,dV-F'^2H_\beta\circ\phi\,du^2+(A'x\,du+A\,dx)^2+(A'y\,du+A\,dy)^2\bigr]$. Matching the $du\,dv$, $du\,dx$, $du\,dy$ terms gives $V_v=A^2/F'$, $V_x=AA'x/F'$, $V_y=AA'y/F'$, so $V=(A^2/F')v+AA'(x^2+y^2)/(2F')+k(u)$. The coefficient of $v\,du^2$ is then $-2F'(A^2/F')'/A^2$, so $A^2/F'=F'^{-5}$ is constant, $F''=0$, $F=au+b$, $A=a^{-2}$, and $V=a^{-5}v+k(u)$. The remaining $du^2$ equation is $A^{-2}[-2ak'-a^2H_\beta(au+b,Ax,\sigma Ay)]=-H_\alpha$. Its $x^0$ part gives $k'=0$; its $x^3$ part holds since $a^2A=1$; its $W$ part gives $W_\alpha(u)=a^2A^3W_\beta(au+b)=a^{-4}W_\beta(au+b)$.

*Step 5.* Lemma 2 with $\kappa=a^{-4}$. ∎

**Lemma 4 (geodesics).** $\partial_v$ is Killing, so along a geodesic $\dot u=cx^2$ with $c=-g(\dot\gamma,\partial_v)/\ell^2$ constant. On a timelike geodesic $c\neq0$ (if $\dot u=0$ then $g(\dot\gamma,\dot\gamma)=\ell^2(\dot x^2+\dot y^2)/x^2\ge0$). Parametrizing by $u$ (with $'=d/du$), a unit timelike geodesic satisfies

$$x''=-\tfrac12H_x+\frac1{\ell^2c^2x^3},\qquad y''=-\tfrac12H_y,$$

and $T(\dot\gamma)=K_\alpha\dot u^4=\tfrac92c^4x^{10}|W_\alpha z^2-1|^2$. For $x\ge1$, using $W\ge1$ and $|z|\ge x$, $T(\dot\gamma)\ge\tfrac92c^4x^{10}(x^2-1)^2$. (The geodesic equations are checked symbolically; see Checks.)

**Lemma 5 (bounded $x$ means extendible).** Let $\gamma$ be a unit timelike geodesic on $[0,\lambda_*)$, $\lambda_*<\infty$, with $x\le X_0$. Then $\gamma$ extends beyond $\lambda_*$.

*Proof.* $|\dot u|\le|c|X_0^2$, so $u$ ranges over a bounded interval $I$ and parametrizes $\gamma$. On $I$, $W_\alpha\le4$ and $|y''|\le4X_0^3|y|$, so $y,y'$ are bounded (Grönwall) and $|\tfrac12H_x|\le B_1$. Put $\mathcal E=\tfrac12x'^2+1/(2\ell^2c^2x^2)$. Then $\mathcal E'=-\tfrac12H_xx'\le B_1\sqrt{2\mathcal E}$, so $\mathcal E$ is bounded on $I$, $x\ge x_->0$ and $x'$ is bounded. From the normalization, $\dot v=[x^2/\ell^2-H\dot u^2+\dot x^2+\dot y^2]/(2\dot u)$ with $|\dot u|\ge|c|x_-^2$, so $\dot v$ and $v$ are bounded. So $(\gamma,\dot\gamma)$ stays in a compact subset of $TM_-$, and $\gamma$ extends. ∎

**Lemma 6 (an exit geodesic with bounded tide).** If $(M,g)$ has a $C^2$-extension, then $M$ contains a timelike geodesic of finite proper length, inextendible at one end, along which $T(\dot\gamma)$ is bounded. If the extension is $C^3$, then also $(\nabla_e\mathcal Q)(\dot\gamma,\dot\gamma,\dot\gamma,\dot\gamma)$ is bounded for unit $e\perp\dot\gamma$, and so is $dT/d\lambda$.

*Proof.* Take $\tilde\gamma$ and $\tilde p=\tilde\gamma(1)$ from [Sb15, Lemma 2.17]. For a $C^2$ metric the geodesic flow is $C^1$, so $\exp_{\tilde p}$ is a $C^1$ diffeomorphism from a neighbourhood of $0$ onto a neighbourhood of $\tilde p$, with differential the identity at $0$. Hence $w_s=\exp_{\tilde p}^{-1}(\tilde\gamma(s))=(s-1)\tilde\gamma'(1^-)+o(s-1)$ is timelike for $s$ near $1$. The geodesic $\sigma(t)=\exp_{\tilde p}(tw_s)$, $t\in[0,1]$, is timelike, with $\sigma(0)\notin\iota(M)$ and $\sigma(1)\in\iota(M)$. Let $t_0=\sup\{t:\sigma(t)\notin\iota(M)\}<1$; since $\iota(M)$ is open, $\sigma(t_0)\notin\iota(M)$ and $\sigma((t_0,1])\subset\iota(M)$. Then $\gamma=\iota^{-1}\circ\sigma$ on $(t_0,1]$ is a timelike geodesic of finite length with no limit in $M$ as $t\to t_0$. Since $\tilde g\in C^2$, $\tilde{\mathcal Q}$ is continuous on the compact set $\sigma([t_0,1])$, and $T(\dot\gamma)=\tilde{\mathcal Q}(\dot\sigma^{\otimes4})$ by naturality, so $T$ is bounded (after normalizing to unit speed). For $\tilde g\in C^3$, $\tilde\nabla\tilde{\mathcal Q}$ is continuous and unit vectors orthogonal to $\dot\sigma$ form a compact set; and $dT/d\lambda=(\nabla_{\dot\gamma}\mathcal Q)(\dot\gamma^{\otimes4})$ since $\dot\gamma$ is parallel. ∎

**Proof of Theorem 2(1).** Lemma 1 gives the field equation. The map $(u,v,x,y)\mapsto(u-k,v,x,y)$ pulls $g_\alpha$ back to $g_{k\cdot\alpha}$ because $W_{k\cdot\alpha}(u)=W_\alpha(u-k)$, and Lemma 3 gives the converse, so $\alpha\mapsto g^-_\alpha$ is a reduction. Continuity: on a compact set $g^-_\alpha$ depends on finitely many bits. Inextendibility: if a $C^2$-extension existed, Lemma 6 would give an incomplete timelike geodesic with $T$ bounded; by Lemma 4, $x$ is bounded along it; by Lemma 5 it extends, a contradiction. ∎

**Proposition 7 (the boundary is reached, and the blow-up law).** On $\{y=0\}$, which is preserved by the geodesic equations, every unit timelike geodesic, followed in the direction of increasing $u$, reaches $x=\infty$ at a finite $u_*$ and in finite proper time, and with $s=u_*-u$, $W_*=W_\alpha(u_*)$ and $A^3=20/(9W_*)$,

$$x=A\,s^{-2/3}(1+o(1)),\qquad\tau=\frac{3}{7|c|A^2}s^{7/3}(1+o(1)),\qquad T\tau^4\to\frac{1800}{2401} .$$

*Proof.* On $y=0$, $x''=\tfrac{W}2x^4+\tfrac32x^2+k/x^3$ with $k=1/(\ell^2c^2)$. The right side is bounded below by a positive constant, so $x'$ becomes positive, and then $x''\ge\tfrac12x^4$ forces blow-up at finite $u_*$; the proper time $\int du/(|c|x^2)$ stays finite. Put $\mathcal E=\tfrac12x'^2-\tfrac{W}{10}x^5-\tfrac12x^3+k/(2x^2)$. A direct computation gives $\mathcal E'=-\tfrac{W'}{10}x^5$. From $d(x'^2)/dx=2x''\ge x^4$ we get $x'\ge x^{5/2}/\sqrt5\,(1-o(1))$, so $|d\mathcal E/dx|=|W'|x^5/(10x')=O(x^{5/2})$ and $\mathcal E=O(x^{7/2})$. Hence $x'=\sqrt{W/5}\,x^{5/2}(1+O(x^{-3/2}))$ and $d(x^{-3/2})/du=-\tfrac32\sqrt{W_*/5}\,(1+o(1))$, which gives $x^{-3/2}=\tfrac32\sqrt{W_*/5}\,s(1+o(1))$, that is, the stated $x$ with $A^{-3}=9W_*/20$. Then $\tau=\int_0^sds'/(|c|x^2)$ gives the stated $\tau$. On $y=0$, $z=ix$ and $T=\tfrac92c^4x^{10}(W x^2+1)^2=\tfrac92c^4W_*^2x^{14}(1+o(1))$. So $T\tau^4\to\tfrac92W_*^2A^{14}\cdot81/(2401A^8)=\tfrac{729}{4802}W_*^2A^6=\tfrac{729}{4802}\cdot\tfrac{400}{81}=\tfrac{1800}{2401}$. ∎

The limit does not depend on the bits, on $c$ or on $\ell$, and the frame components of the Weyl tensor grow like $\tau^{-2}$. Timelike geodesics never reach $x\to0$ in finite proper time (by the bound on $\mathcal E$ in Lemma 5), and by Lemmas 4–5 every incomplete timelike geodesic has $\sup x=\infty$.

### Part C: the $\Lambda>0$ family

**Construction.** Let $\kappa=\Lambda/3=L^{-2}$, $r^2=x^2+y^2$, $t=\Lambda r^2/12$, $P=1+t$, $Q=1-t$, $f=Q/P$, $F=f^2$. On $M_+=\mathbb R_u\times\mathbb R_v\times D$, $D=\{r^2<12/\Lambda\}$, let

$$g_\alpha=\frac{dx^2+dy^2}{P^2}-2F\,du\,dv+\bigl(\kappa Fv^2-fH_\alpha\bigr)du^2,\qquad H_\alpha=W_\alpha(u)\,h_1,\qquad h_1=(x^2-y^2)\frac{3+t}{1+t} .$$

$(D,\sigma)$, $\sigma=|d\mathbf x|^2/P^2$, is the open hemisphere of the round sphere of radius $L$, and $f=\cos\theta$ where $\theta$ is the polar angle from its centre. $D\cong\mathbb R^2$, so $M_+\cong\mathbb R^4$ by a fixed diffeomorphism $\Psi_+$; put $g^+_\alpha=\Psi_+^*g_\alpha$. The $(u,v)$ block has determinant $-F^2<0$. These are Kundt waves in de Sitter space in the form of [GP09; BP99]; we use the references only for attribution and check the field equations directly.

**Lemma 8 (field equation and tide; symbolic).** For any $H(u,x,y)$, $\operatorname{Ric}-\Lambda g=\tfrac{QP}2\bigl(H_{xx}+H_{yy}+\tfrac{2\Lambda}3H/P^2\bigr)du^2$. Both $h_1$ and $h_2=2xy(3+t)/(1+t)$ solve $\Delta h+\tfrac{2\Lambda}3h/P^2=0$, so $\operatorname{Ric}=\Lambda g_\alpha$. Moreover $\mathcal Q[g_\alpha]=K_\alpha\,du^4$ with $K_\alpha=18W_\alpha(u)^2Q^2P^2>0$. (The field equation is checked symbolically for general $\Lambda$, and $\mathcal Q$ at $\Lambda=12$; the general case follows by scaling: with $\lambda^2=12/\Lambda$ and $(u,v,x,y)=\lambda(U,V,X,Y)$, $g_\Lambda=\lambda^2g_{12}[\tilde W]$ with $\tilde W(U)=\lambda^2W(\lambda U)$, and $\mathcal Q$ is invariant under constant rescaling of the metric.)

**Lemma 9 (rigidity of the Kundt family).** If $\phi:M_+\to M_+$ is a diffeomorphism with $\phi^*g_\beta=g_\alpha$, then $\beta$ is a shift of $\alpha$.

*Proof.* In this proof $F(u)$ denotes the reparametrization of Lemma 3, not the function $F=f^2$ of the construction. *Steps 1–2* are as in Lemma 3: $\tilde u\circ\phi=F(u)$ with $F$ a diffeomorphism of $\mathbb R$, $F'^4K_\beta\circ\phi=K_\alpha$, and $\phi$ induces isometries $M_u$ of the hemisphere $(D,\sigma)$ not depending on $v$.

*Step 3.* Taking positive square roots, and using $QP=1-t^2$, $(1-\tilde t^2)=c(u)(1-t^2)$ with $c=W_\alpha/(F'^2W_\beta\circ F)>0$. $M_u$ is onto $D$, and both sides have supremum $1$ over $D$, attained at the centre. So $c=1$, $\tilde t=t$, $M_u$ fixes the centre, and $W_\alpha(u)=F'(u)^2W_\beta(F(u))$. An isometry is determined by its 1-jet at a point, and the rotations and reflections about the centre are isometries, so $M_u=R_{\theta(u)}D_s$ with $D_s=\operatorname{diag}(1,s)$, $s=\pm1$ constant.

*Step 4.* Write $\tilde v\circ\phi=V$. Since $P,Q,f$ are radial they are preserved. With $J(x,y)=(-y,x)$, $|d\tilde{\mathbf x}|^2=|d\mathbf x|^2+2s\theta'(x\,dy-y\,dx)du+\theta'^2r^2du^2$. Matching $du\,dv$ gives $V_v=1/F'$; matching $du\,dx$ and $du\,dy$ gives $V_x=-s\theta'y/(F'Q^2)$ and $V_y=s\theta'x/(F'Q^2)$. Since $x\partial_xQ+y\partial_yQ=-2t$, the integrability condition is $\partial_xV_y-\partial_yV_x=2s\theta'P/(F'Q^3)=0$, so $\theta'=0$ and $V=v/F'+h(u)$. In the $du^2$ term, the coefficient of $v$ is $2FF''/F'+2\kappa FF'h$, so $h=-F''/(\kappa F'^2)$. The $v$-independent part reads $F(-2F'h'+\kappa F'^2h^2)=f(F'^2H_\beta\circ\phi-H_\alpha)$. Dividing by $f$ and evaluating at the centre ($h_1=0$, $f=1$) gives $-2F'h'+\kappa F'^2h^2=(2/\kappa)S(F)=0$, where $S(F)=F'''/F'-\tfrac32(F''/F')^2$ is the Schwarzian. With $w=|F'|^{-1/2}$, $S(F)=-2w''/w$, so $w=mu+n>0$ on all of $\mathbb R$, forcing $m=0$: $F=au+b$, $h=0$, $V=v/a$. Finally $h_1\circ R_\theta D_s=\cos2\theta\,h_1-s\sin2\theta\,h_2$, and $h_1,h_2$ are linearly independent, so $W_\alpha h_1=a^2W_\beta(au+b)(\cos2\theta\,h_1-s\sin2\theta\,h_2)$ forces $\sin2\theta=0$ and, by positivity of $W$, $\cos2\theta=1$ and $W_\alpha(u)=a^2W_\beta(au+b)$.

*Step 5.* Lemma 2 with $\kappa=a^2$. ∎

**Geodesic identities.** Along a geodesic put $\Omega=f^2\dot u=-g(\dot\gamma,\partial_v)$, $J=\Omega v$, $E^2=f^2(1+|\dot{\mathbf x}|_\sigma^2)$, $R=\Omega^2/f^3$, $ds=d\lambda/f^2$ and $A=d\ln f/ds=f\dot f$. $\Omega$ has constant sign on a timelike geodesic (it solves $\dot\Omega=-\kappa v\Omega^2/F$, and $\Omega\equiv0$ would make $\dot\gamma$ spacelike or null), and we take $\Omega>0$. From the Lagrangian $\tfrac12g(\dot\gamma,\dot\gamma)$ and the normalization $g(\dot\gamma,\dot\gamma)=-1$:

- (K1) $\dot\Omega=-\kappa J\Omega/F$;
- (K2) $D_\sigma\dot{\mathbf x}/d\lambda=-\nabla\ln f\,(1+|\dot{\mathbf x}|^2)-\tfrac12f^2\nabla(H/f)\,\dot u^2$;
- (K3) $dE^2/d\lambda=-\Omega^2\langle\dot{\mathbf x},\nabla(H/f)\rangle$;
- (K4) $\dot J=\tfrac12(1+|\dot{\mathbf x}|^2)-\kappa J^2/(2F)-\tfrac12fH\dot u^2$;
- (K5) $T(\dot\gamma)=18W^2(QP)^2\dot u^4=18W^2P^4R^2$, using $QP=4f/(1+f)^2$ and $P=2/(1+f)$.

For (K1), the $v$ Euler–Lagrange equation is $\tfrac d{d\lambda}(-f^2\dot u)=\kappa f^2v\dot u^2$. For (K4), the normalization gives $2f^2\dot u\dot v=1+|\dot{\mathbf x}|^2+\kappa J^2/F-fH\dot u^2$. (K2) follows from the transverse Euler–Lagrange equation after eliminating $\dot u\dot v$ with the same identity, and (K3) from (K2) since $\langle\dot{\mathbf x},\nabla\ln f\rangle=\dot f/f$. Using $\operatorname{Hess}_\sigma f=-(f/L^2)\sigma$ and $|\nabla f|^2=(1-f^2)/L^2$ one also gets

- (R1) $dA/ds=A^2-(E^2-f^4)/L^2-\tfrac12f\Omega^2\langle\nabla f,\nabla(H/f)\rangle$;
- (R2) $E^2-f^2-L^2A^2=f^2L^2(\cos^2\theta\,\dot\theta^2+\sin^2\theta\,\dot\phi^2)\ge0$, so $|A|\le E/L$ and $E\ge f$.

Finally $\Gamma^u_{iu}=\partial_i\ln f$ and $\Gamma^u_{iv}=\Gamma^u_{ij}=0$, so $\nabla_i(K\,du^4)=(\partial_iK-4K\partial_i\ln f)\,du^4$. With $L=1$ and $\psi=\tfrac\pi2-\theta$ (so $f=\sin\psi$),

- (G) $(\nabla_{\partial_\psi}\mathcal Q)(Y^{\otimes4})=-\cos\psi\bigl(2/f+4/(1+f)\bigr)T(Y)$.

**Lemma 10 (bounded tide and $f$ bounded below means extendible).** Let $\gamma$ be a unit timelike geodesic on $[0,\lambda_*)$, $\lambda_*<\infty$, with $T\le B$ and $f\ge f_0>0$. Then $\gamma$ extends.

*Proof.* $T\ge18(QP)^2\dot u^4$ and $QP\ge f$, so $\dot u$ and $u$ are bounded. On the compact cap $\{f\ge f_0\}$, $|\nabla(H/f)|\le C_1$. $T\ge18R^2$ bounds $R$ and hence $\Omega$; (K3) with $|\dot{\mathbf x}|\le E/f$ bounds $dE/d\lambda$, so $E$ and $|\dot{\mathbf x}|$ are bounded. By (K4), $\dot J\le C_3$, so $J$ is bounded above. If $J$ were unbounded below, $\dot J\ge-C_3-\kappa J^2/(2f_0^2)$ would force $\int(-J)\,d\lambda=\infty$ near the blow-up, and (K1) would give $\Omega\to\infty$, a contradiction. So $J$ is bounded, (K1) bounds $\ln\Omega$, $v=J/\Omega$ is bounded, and $\dot v$ (from the normalization) is bounded. So $(\gamma,\dot\gamma)$ stays in a compact subset of $TM_+$. ∎

**Lemma 11 (scalar lemma).** If $z'=\pm(z^2-e^2)+\varepsilon(\sigma)$ on $[\sigma_0,\infty)$ with $e>0$, $\varepsilon\to0$ and $z$ bounded, then $z\to e$ or $z\to-e$.

*Proof.* Outside the $\delta$-neighbourhoods of $\pm e$, $|z^2-e^2|$ eventually exceeds $2|\varepsilon|$, so $z'$ has a fixed sign on each of the three remaining intervals and $z$ cannot stay in any of them (it would drift monotonically and, being bounded, converge to a point where $z^2=e^2$). The neighbourhood of the stable root is eventually invariant, and if $z$ stays forever near the unstable root it converges to it. ∎

**Lemma 12 (exits with $f\to0$).** Let $\gamma$ be as in Lemma 10 but with $\inf f=0$ and $T\le B$. Then $R\le b^2:=\sqrt{B/18}$, $E$ is bounded, and $J$ is bounded. Moreover $s_{\rm end}=\int d\lambda/f^2=\infty$, $f\to0$, and $E\to0$.

*Proof.* $T\ge18R^2$ bounds $R$. Near the equator $|\nabla(H/f)|\le C/f^2$ and $|\dot{\mathbf x}|\le E/f$, so (K3) gives $|dE^2/d\lambda|\le C\Omega^2E/f^3=CRE$, hence $|dE/d\lambda|\le\tfrac12Cb^2$ and $E\le E_M$ on the finite interval. In $s$-time $(\ln\Omega)_s=-\kappa J$ and $J_s=\tfrac12(E^2-\kappa J^2)-\tfrac12RHf^2$, and as in Lemma 10 these force $J$ to be bounded. (a) If $s_{\rm end}<\infty$, $(\ln\Omega)_s$ is bounded on a finite interval, so $\Omega$ is bounded below, and $f^3=\Omega^2/R\ge\Omega^2/b^2$ is bounded below, contradicting $\inf f=0$. (b) So $s_{\rm end}=\infty$. Then $f_s=fA$ is bounded and $\int f^2ds=\lambda_*<\infty$, so $f\to0$. Also $|E_s|\le Cf^2$ is integrable, so $E\to E_*$. Suppose $E_*>0$. All wave terms are $O(f^2)$, so $J_s=\tfrac12(E_*^2-\kappa J^2)+o(1)$ and, by (R1), $A_s=A^2-E_*^2/L^2+o(1)$. By Lemma 11, $A\to\pm E_*/L$ and $J\to\pm LE_*$. $A\to+E_*/L$ would make $f$ grow; $J\to-LE_*$ would make $\Omega$ grow while $\Omega\le bf^{3/2}\to0$. So $A\to-E_*/L$, $J\to LE_*$, and $(\ln R)_s=-2\kappa J-3A\to E_*/L>0$, so $R\to\infty$, a contradiction. Hence $E_*=0$. ∎

The class of Lemma 12, **(2b-ii): $s_{\rm end}=\infty$, $f\to0$ and $E\to0$**, is the approach to the circle at the light cone of the equator with the fibre Casimir $E^2$ (conserved in pure de Sitter space, by (K3)) driven to zero. Bounded tide alone does not exclude it.

**Proof of Theorem 2(2).** The field equation is Lemma 8, the reduction is Lemma 9 together with the shift $(u,v,x,y)\mapsto(u-k,v,x,y)$, and continuity is as before. Suppose a $C^3$-extension exists and take $\gamma$ from Lemma 6. By Lemmas 10 and 12, $\gamma$ is in class (2b-ii). Set $L=1$; this loses nothing, since the scaling in Lemma 8 is a constant rescaling of the metric composed with a diffeomorphism and the profile change $W\mapsto\lambda^2W(\lambda\,\cdot)$, under which all the estimates above keep their form. The vector $e=(\partial_\psi+\dot\psi\dot\gamma)/(1+\dot\psi^2)^{1/2}$ is a unit vector orthogonal to $\dot\gamma$, and by (G)

$$(1+\dot\psi^2)^{1/2}(\nabla_e\mathcal Q)(\dot\gamma^{\otimes4})=-\cos\psi\Bigl(\frac2f+\frac4{1+f}\Bigr)T+\dot\psi\,\frac{dT}{d\lambda} .$$

The left side and $dT/d\lambda$ are bounded (Lemma 6), so $(2\cos\psi/f)T\le B_1(1+2|\dot\psi|)$. Since $f\dot\psi\cos\psi=A$ and $|A|\le E$, $f|\dot\psi|\le E/\cos\psi$, and $T\le\frac{B_1}{2\cos\psi}(f+2E/\cos\psi)\to0$. By (K5), $R\to0$.

Rescale by $E$: $\alpha=A/E$, $\iota=J/E$, $q=f/E\in(0,1]$ (by (R2)), and $d\varsigma=E\,ds$. Since $|d\ln f/ds|=|A|\le E$ and $\ln f\to-\infty$, $\varsigma\to\infty$. From (R1), (K3), (K4), with $|d\ln E/ds|\le CRf^2/E$ and $'=d/d\varsigma$,

$$\alpha'=\alpha^2-1+o(1),\qquad\iota'=\tfrac12(1-\iota^2)+o(1)(1+|\iota|),\qquad(\ln q)'=\alpha+o(1),\qquad(\ln R)'=-2\iota-3\alpha,$$

with $|\alpha|\le1$. By Lemma 11, $\alpha\to\pm1$; $\alpha\to+1$ would make $q\to\infty$, contradicting $q\le1$, so $\alpha\to-1$. Then $\iota\to1$, $\iota\to-1$, or $\iota\to-\infty$, giving $(\ln R)'\to1$, $5$ or $+\infty$, so $R\to\infty$, contradicting $R\to0$. Hence no $C^3$-extension exists. A smooth extension is in particular $C^3$. ∎

## Checks

All symbolic checks use sympy with a generic curvature routine (Christoffel symbols, Riemann, Ricci, Weyl via the Schouten tensor, and $\mathcal Q_{abcd}=C_{aebf}C_{cgdh}g^{eg}g^{fh}$), in a single process on a laptop.

| Check | Result | Time |
| --- | --- | --- |
| Siklos, general $H(u,x,y)$: $\operatorname{Ric}-\Lambda g=\tfrac12(H_{xx}+H_{yy}-2H_x/x)du^2$, $\Lambda=-3/\ell^2$ | identity holds | <1 s |
| Siklos, $H_\alpha$ with $W(u)$ arbitrary: $\operatorname{Ric}=\Lambda g$; $\mathcal Q_{uuuu}=\tfrac92x^2|Wz^2-1|^2$; all other 255 components of $\mathcal Q$ zero | all hold | <1 s |
| Siklos geodesic equations in $u$-parametrization (Lemma 4) | $x''=-\tfrac12H_x+1/(c^2\ell^2x^3)$, $y''=-\tfrac12H_y$ | <1 s |
| Kundt, general $H$, symbolic $\Lambda$: field equation of Lemma 8; $h_1,h_2$ solve it; control $x^2-y^2$ fails | all hold | about 15 s |
| Kundt, $\Lambda=12$: $\operatorname{Ric}=12g$; $\mathcal Q_{uuuu}=18W^2Q^2P^2$; all other components zero | all hold | about 3 s |
| Blow-up law (Prop. 7), numerical: $y=0$ geodesics with bits all 0, all 1, alternating, $c\in\{1,10\}$, integrated to $x=10^6$ with `scipy.integrate.solve_ivp` (rtol $10^{-12}$) | $T\tau^4=0.7496876$ in all six runs; $1800/2401=0.7496876$ | about 1 s |
| Golden boost: $\cosh(ns_0)=L_{2n}/2$, $\sinh(ns_0)=\sqrt5F_{2n}/2$ for $n\le8$; $\tanh s_0=\sqrt5/3$ | hold | <1 s |

Reproduction recipe for the curvature checks (the Kundt metric is shown; for Siklos replace `g` by $(\ell^2/x^2)(-2du\,dv-H\,du^2+dx^2+dy^2)$):

```python
import sympy as sp
u, v, x, y = sp.symbols('u v x y', real=True); X = [u, v, x, y]
W = sp.Function('W')(u); Lam = 12; r2 = x**2 + y**2; t = Lam*r2/12
P, Q = 1 + t, 1 - t; f = Q/P; F = f**2; kap = sp.Rational(Lam, 3)
H = W*(x**2 - y**2)*(3 + t)/(1 + t)
g = sp.Matrix([[kap*F*v**2 - f*H, -F, 0, 0], [-F, 0, 0, 0], [0, 0, 1/P**2, 0], [0, 0, 0, 1/P**2]])
gi = g.inv().applyfunc(sp.cancel); n = 4; S = sp.cancel
G = [[[S(sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(n))/2)
       for c in range(n)] for b in range(n)] for a in range(n)]
R = [[[[S(sp.diff(G[a][b][d], X[c]) - sp.diff(G[a][b][c], X[d]) + sum(G[a][c][e]*G[e][b][d] - G[a][d][e]*G[e][b][c] for e in range(n)))
        for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
Rl = [[[[S(sum(g[a, e]*R[e][b][c][d] for e in range(n))) for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
Ric = sp.Matrix(n, n, lambda b, d: S(sum(R[a][b][a][d] for a in range(n)))); Rs = S(sum(gi[a, b]*Ric[a, b] for a in range(n) for b in range(n)))
print((Ric - Lam*g).applyfunc(sp.simplify) == sp.zeros(4, 4))
Pt = lambda a, b: (Ric[a, b] - Rs*g[a, b]/6)/2
C = [[[[S(Rl[a][b][c][d] - (g[a, c]*Pt(b, d) - g[a, d]*Pt(b, c) - g[b, c]*Pt(a, d) + g[b, d]*Pt(a, c)))
        for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
Cu = [[[[sum(gi[e, e2]*gi[f2, f3]*C[c][e2][d][f3] for e2 in range(n) for f3 in range(n)) for f2 in range(n)] for d in range(n)] for e in range(n)] for c in range(n)]
Quuuu = S(sum(C[0][e][0][f2]*Cu[0][e][0][f2] for e in range(n) for f2 in range(n)))
print(sp.simplify(Quuuu - 18*W**2*Q**2*P**2))
```

Reproduction recipe for the blow-up law: integrate $x''=\tfrac W2x^4+\tfrac32x^2+1/(\ell^2c^2x^3)$ from $u=0.3$, $x=1$, $x'=0.5$ until $x=10^6$; with $w=x^{-3/2}$, which is asymptotically linear in $u$, estimate the remaining proper time as $\tau=\tfrac37w^{7/3}/(c|w'|)$, and compare $T\tau^4$, $T=\tfrac92c^4x^{10}(Wx^2+1)^2$, with $1800/2401$.

## Scope and remarks

**What the results say about Problem 5.** Read literally, AF with the vacuum equation is rich (Theorem 1), and so are VS$_\pm$ (Theorem 2). Theorem 1 is elementary: its members are extendible, so it shows only that the literal question is easy. The question has content when maximality or inextendibility is imposed. Under the reading "smooth-inextendible $\Lambda$-vacua on $\mathbb R^4$", VS$_-$ and VS$_+$ are rich by Theorem 2, and the VS$_-$ members are even $C^2$-inextendible.

**What is not claimed.**

- Theorem 1 satisfies vacuum, global hyperbolicity, exactly flat Cauchy data and Minkowskian behaviour near spatial infinity and past null infinity. It fails any definition of asymptotic flatness that requires a complete future null infinity, because $\tau^2\to\infty$ along future null infinity at retarded times $u>0$; it also fails maximality and inextendibility.
- For $\Lambda>0$, $C^2$-inextendibility is open in exactly one case, the class (2b-ii) of Lemma 12. We have numerical evidence that it is not reached, not a proof.
- Global hyperbolicity is not addressed for the $\Lambda\neq0$ families, and neither is the maximal globally hyperbolic development version of VS$_\pm$. $C^0$ or Lipschitz inextendibility is not addressed.
- The DCD family and AF with maximality, a complete future null infinity or inextendibility are not addressed.
- The golden rapidity $2\ln\varphi$ in Theorem 1 is a convenient choice that makes the clock the map $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ with Lucas–Fibonacci coordinates; any rapidity works.

**Priority.** The Siklos and Kundt metrics are classical [Po98; BP99; GP09], as is the idea of coding a sequence into a wave profile, which is how [PSC23] prove their Theorem 3 with plane waves. We did not find the inextendibility statements of Theorem 2, or the observation of Theorem 1, in the literature. For Siklos waves, Podolský [Po98] describes the curvature singularity at $x=\infty$ reached by timelike geodesics in finite proper time; Lemma 6 and Proposition 7 make this quantitative.

## References

- [BP99] J. Bičák and J. Podolský, *Gravitational waves in vacuum spacetimes with cosmological constant. I. Classification and geometrical properties of nontwisting type N solutions* and *II. Deviation of geodesics and interpretation of nontwisting type N solutions*, J. Math. Phys. 40 (1999), arXiv:gr-qc/9907048 and arXiv:gr-qc/9907049.
- [GP09] J. B. Griffiths and J. Podolský, *Exact Space-Times in Einstein's General Relativity*, Cambridge University Press, 2009.
- [On83] B. O'Neill, *Semi-Riemannian Geometry with Applications to Relativity*, Academic Press, 1983.
- [Po98] J. Podolský, *Interpretation of the Siklos solutions as exact gravitational waves in the anti-de Sitter universe*, Class. Quantum Grav. 15 (1998) 719–733, arXiv:gr-qc/9801052.
- [PSC23] A. Panagiotopoulos, G. Sparling and M. Christodoulou, *Incompleteness theorems for observables in general relativity*, Phys. Rev. Lett. 131 (2023) 171402, arXiv:2305.04818.
- [Sb15] J. Sbierski, *The $C^0$-inextendibility of the Schwarzschild spacetime and the spacelike diameter in Lorentzian geometry*, arXiv:1507.00601 (Definition 2.15 and Lemma 2.17).
