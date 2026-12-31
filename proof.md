# What a calibrated diffraction spectrum determines

## Setup

Take a circular thin lens with convergence $\kappa$ on $[0,R]$, $R=3/2$, positive and $C^2$ there with $\kappa(0)>1$, $\kappa'(0)=0$ and $\kappa'(r)<0$ for $0<r\le R$. Outside the disk the convergence vanishes. The edge may have a jump. Normalize the dimensionless mass and delay by
$$
 m(r)=2\int_0^r v\kappa(v)\,dv,\quad m(R)=99/64,\qquad
 \phi'(r)=r-m(r)/r,\quad \phi(R)=0 .
$$
Use the continuous derivative at zero. Our observable at offset $y$ is the finite disk integral
$$
 S_y(w)=\int_0^R\int_0^{2\pi}\exp[iw(\phi(r)-yr\cos\theta)]\,r\,d\theta\,dr
 \quad(w>0).
$$
It is equivalent for exact comparisons to complex wave amplification with a common time origin, known normalization and source position. In the full diffraction integral the omitted factor is $w e^{iwy^2/2}/(2\pi i)$ and the exterior contribution is known, since $\phi(r)=(r^2-R^2)/2-m(R)\log(r/R)$ there. One can subtract before removing any common oscillatory integral regulator.

Put $s=r^2/2$, $L=R^2/2$ and $\Phi(s)=\phi(\sqrt{2s})$. Then $\Phi'(s)=1-m(r)/r^2$ is strictly increasing because the average convergence inside each radius exceeds the boundary value. Its limits at the two ends have opposite signs. Thus $\Phi$ has a unique minimum at the Einstein radius in area coordinates. Recovery of $\phi$ gives $\kappa$ by
$$
 \kappa(r)=1-\Phi'(s)-s\Phi''(s)
$$
for $r>0$ and by continuity at zero.

For $y=1/32$ write
$$
 A(r)=\phi(r)+yr,\qquad B(r)=\phi(r)-yr.
$$
The minimum of $B$ occurs at a unique radius $c$ beyond the Einstein radius. Indeed $\phi'=r\Phi'(s)$ increases strictly from zero beyond that radius to $15/32$ at $R$. Thus $B$ decreases up to $c$ and increases thereafter. Suppose $A'$ has exactly two zeros, both simple and interior, denoted by $a<b$. Both are inside the Einstein radius. The function $A$ increases to $a$, decreases to $b$, then increases. These three stationary points give the three geometrical images because the angular equation allows only the two axial directions, the origin is nonstationary and the exterior has $\phi'>y$.

## Results

For two admissible profiles use subscripts 1 and 2.

1. Suppose $S_{y,1}=S_{y,2}$ at every frequency and the profiles differ. Let $d$ be the largest radius in the closure of $\{r:\phi_1(r)\ne\phi_2(r)\}$. Then
$$
 d>\max_i c_i,\qquad A_1(d)=A_2(d)\le\max_i A_i(a_i).
 \tag{1}
$$
In particular there is injectivity on the subclass $A(a)\le A(c)$. The proposed question concerns the complementary strict inequality.
2. Knowing both $S_0$ and $S_y$ gives uniqueness for the whole class.
3. Knowing only $S_0$ allows infinitely many profiles even under $A(a)>A(c)$. See [example.md](example.md), which also checks an explicit pair against $S_y$.

These statements concern exact data without a finite resolution or a phase ambiguity.

## A one-sided inversion

The spectrum is the Fourier transform of the pushforward of disk area by $t=\phi(r)-yr\cos\theta$. Since this is a finite real measure of compact support, all positive frequencies determine it. For instance the transform is entire, and its derivatives at zero give all the moments, which determine the measure by polynomial approximation on a compact interval. For $y>0$ its density is
$$
 g(t)=\int_{B(r)<t<A(r)}
 \frac{2r\,dr}{\sqrt{(A(r)-t)(t-B(r))}} . \tag{2}
$$
Changing variables in the two angular half-circles proves (2), interpreted almost everywhere.

Suppose the delays of two profiles agree at $d>0$ and everywhere to its right. We use either of two local tests.

* For the upper test, $A_i$ increases strictly just to the left of $d$ with positive derivative there. For some small $\eta>0$ this holds on $(d-\eta,d)$ and both $A_i$ stay uniformly below their common value at $d$ on the closed support of the difference in $[0,d-\eta]$.
* For the lower test, $B_i$ decreases strictly with negative derivative on $(d-\eta,d)$ and both $B_i$ stay uniformly above their common value at $d$ on the same inner support.

Take $\eta<d$. Either test forces the profiles to agree just to the left of $d$ if their spectra agree. This also works if the derivative at $d$ itself vanishes.

Indeed delete the identical outer contributions to (2). Near the selected end of the remaining delays, radii in $[0,d-\eta]$ contribute equal amounts because any differing radii are excluded there. Let $x$ be delay measured inward from the common end, $A_i(d)-t$ or $t-B_i(d)$. Write $r_i(u)$ for the inverse of $u=A_i(d)-A_i(r)$ or $u=B_i(r)-B_i(d)$ on this final interval. It decreases from $d$. The remaining densities agree almost everywhere for sufficiently small positive $x$ and have form
$$
 G_i(x)=\int_0^x
 \frac{2r_i(u)(-r_i'(u))}{\sqrt{(x-u)(2yr_i(u)-x+u)}}\,du .
$$
We choose $x$ below both terminal inverse ranges and below $y(d-\eta)$. Each inverse is absolutely continuous up to zero since it is smooth in the interior, monotone, and continuous at zero, so the fundamental theorem on truncated intervals passes to the endpoint.

Integrate $G_i(x)$ against $(z-x)^{-1/2}$ from 0 to $z$. By Tonelli and $x=u+(z-u)v$, the result is
$$
 \int_0^z K(z-u,r_i(u))(-r_i'(u))\,du,\qquad
 K(h,r)=2r\int_0^1\frac{dv}{\sqrt{v(1-v)(2yr-hv)}} .
$$
Here $K$ and its first $h$ derivative are bounded, and $K(0,r)=\pi\sqrt{2r/y}$ is bounded away from zero. Put $H(h,r)=\int_r^d K(h,q)dq$. The chain rule shows that the last expression equals
$$
 H(0,r_i(z))+\int_0^z \partial_h H(z-u,r_i(u))\,du .
$$
Subtract for the two profiles. The first term controls $|r_1(z)-r_2(z)|$ from below by a fixed multiple. The integrand difference is bounded above in modulus by a constant times $|r_1(u)-r_2(u)|$. Grönwall's inequality gives equality of the inverses and hence of the profiles on a left neighborhood. This argument requires no sign restriction or finite number of sign changes of the profile difference.

## Proof of (1)

If the profiles differ, $d>0$ by continuity. Their values and first derivatives at $d$ agree by outer equality, using the fixed mass and normalization when $d=R$. If $d\le c_i$ for either index, the signs of $B_i'(d)$ imply the same for both. Strict decrease of both $B_i$ to $d$ makes the lower test applicable, contradicting the definition of $d$. Therefore $d>c_i$ for both. If $A_i(d)$ exceeds both inner maxima, each $A_i$ has a unique maximum on $[0,d]$ at $d$, with positive derivative. The upper test yields the same contradiction. This proves (1).

## Why adding aligned data is sufficient

Suppose a distinct pair has both spectra in common. By (1), $d$ lies strictly on both outer rising branches of $\phi_i$. Let $\tau=\phi_i(d)$ and $s_d=d^2/2$. For $t>\tau$ each sublevel set of $\Phi_i$ in $[0,L]$ is a nonempty interval whose right endpoint is the same for both profiles, by equality on $[s_d,L]$. The aligned delay measure gives $2\pi$ times its length. Thus the two intervals coincide for every $t>\tau$. It follows that wherever either profile exceeds $\tau$, they agree, since those thresholds distinguish unequal values if the larger is above $\tau$.

Consequently $\phi_i(r)\le\tau$ on the closed support of the difference. There $A_i(r)\le\tau+yr$, with a uniform strict gap from $\tau+yd$ for $r\le d-\eta$. Both $A_i$ increase near $d$. The upper test forces equality on a left neighborhood of $d$, the desired contradiction. With just $S_y$, equality of the aligned sublevel lengths is unavailable. In particular when $A(a)>A(c)$ the upper test can encounter overlapping contributions from the inner maximum and the outer rising branch.
