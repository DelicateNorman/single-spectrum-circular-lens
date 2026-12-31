# An exact degeneracy at zero offset and a test at nonzero offset

Take $R=3/2$, $y=1/32$, $s=r^2/2$, $0\le s\le9/8$. Start with
$$
 \kappa(r)=\tfrac54-\tfrac12r^2,\quad
 m(r)=\tfrac54r^2-\tfrac14r^4,\quad
 \Phi(s)=\tfrac14(s-\tfrac12)^2-\tfrac{25}{256},\qquad \phi(r)=\Phi(s).
$$
This gives $\kappa(R)=1/8$, $m(R)=99/64$, $\phi(R)=0$. The two roots of $A'=(r^3-r)/4+y$ are in $(1/8,1/6)$ and $(9/10,1)$. The positive root of $B'=(r^3-r)/4-y$ lies in $(1,11/10)$. These counts follow from the signs and the single positive turning point of the cubic. The required overlap is strict because
$$
 A(a)> A(0)=-9/256,\qquad
 A(c)< \phi(11/10)+(11/10)y<-9/256 .
$$

## Moving the two inverse branches together

Write $u=(2s-1)^2$ and
$$
 h(s)=\big[(u-1/16)(1/4-u)\big]_+^5,\qquad
 z=s+\epsilon h(s),\qquad \widetilde\Phi(z)=\Phi(s),\qquad 0<\epsilon\le1.
$$
Here $[x]_+=\max(x,0)$. The support intervals are $[1/4,3/8]$ and $[5/8,3/4]$. The map is a $C^4$ increasing bijection fixing their endpoints, as verified below. Use $\widetilde\phi(r)=\widetilde\Phi(r^2/2)$ and recover the new convergence by the formula in [proof.md](proof.md).

All these profiles have the same aligned spectrum. Indeed the difference for any continuous test function $F$ of the aligned delay, divided by $2\pi$, is
$$
 \epsilon\int_0^{9/8} F(\Phi(s))h'(s)\,ds=0
$$
by reflection about $s=1/2$ on the support. The profiles are distinct because the area coordinate of a given level on a moved rising branch depends strictly on $\epsilon$.

## Admissibility at finite amplitude

On either support interval the polynomial $g=(u-1/16)(1/4-u)$ obeys
$$
 0\le g<1/100,\quad |g'|\le1,\quad |g''|\le10,\quad |g'''|\le96
$$
using $|u'|\le2$, $u''=8$. Differentiating $h=g^5$ gives
$$
 |h'|<10^{-6},\qquad |h''|<10^{-4},\qquad |h'''|<1/100 .
$$
For $P=dz/ds$ we may therefore use $0.99<P<1.01$. In the following derivatives on the left are taken in $z$, and those on the right in $s$.
$$
 \widetilde\Phi'=\frac{\Phi'}P,\qquad
 \widetilde\Phi''=\frac1{2P^2}-\frac{\Phi'P'}{P^3},\qquad
 \widetilde\Phi'''=-\frac{3P'}{2P^4}-\frac{\Phi'P''}{P^4}+
                  \frac{3\Phi'(P')^2}{P^5}.
$$
Since $|\Phi'|\le 1/8$ here, $\widetilde\Phi''>0.48$ and $|\widetilde\Phi'''|<0.01$. Thus $d\widetilde\kappa/dz=-2\widetilde\Phi''-z\widetilde\Phi'''<0$ on the supports. The new convergence is $C^2$ on the disk, unchanged near the center and edge, with the same mass and positive edge value. On either moved interval $|\widetilde\phi'(r)|=r|\Phi'(s)|/P\ge(7/10)/(16\cdot1.01)>y$, since $z\ge1/4$ and $|\Phi'(s)|\ge1/16$. Hence all three images and their delays are unchanged. The overlap condition persists.

## A nonzero cubic residual

For $y=1/32$ the angular mean of the cubed delay is $\Phi(s)^3+3y^2s\Phi(s)$. The aligned cubic part has already been shown invariant. For the rest, using $zz'-s=(\epsilon s h+\epsilon^2h^2/2)'$, the difference of third moments divided by $2\pi$ is
$$
 3y^2\int_0^{9/8}\Phi(s)(zz'-s)\,ds
 =-\frac{3y^2\epsilon}{2}\int_0^{9/8}(s-1/2)^2h(s)\,ds<0 .
$$
The quadratic term in $\epsilon$ cancels by reflection, as does the contribution of $s=1/2$ in $s=(s-1/2)+1/2$. Thus even though the aligned spectra and the three geometrical image delays agree, this pair cannot be a counterexample for the single off-axis spectrum. The calculation uses one sign for the displacement. It does not exclude more general coincidences.
