# A weighted two-variable bound

Let $0.5018\le c\le0.51$, $q=1-c$ and $1/[2(1-\sqrt q)]<b<1/c$.
For measurable $y,z\ge0$ on $[0,\infty)$ with $y+z\le1$ let
$$
 L(u)=\int_0^\infty e^{-v}z(u+v)\,dv,\qquad
 G(u)=1-\int_0^\infty e^{-v}y(u+v)\,dv.
$$
Assume $L(0)=c$ and $G(u)\ge c$ everywhere. With $\gamma=0.706$ and
$f(G)=\max\{1,(G/\gamma)^{b-1}\}$ we prove
$$
 b\int_0^\infty z(u) f(G(u))\exp\left(-b\int_0^u y(v)\,dv\right)du
                 > f(G(0)).                                      \tag{C1}
$$
This is the deterministic input of [the escape proof](escape.md).

## 1. A potential

The state variables satisfy $0\le L\le G\le1$ and
$L'=L-z,\ G'=G-1+y$ almost everywhere. A lower bound $V(L,G)$ on
the remaining integral can be certified by the three inequalities
$$
 \begin{aligned}
 T_0&=L V_L+(G-1)V_G\ge0,\\
 T_y&=L V_L+G V_G-bV\ge0,\\
 T_z&=T_0+b f(G)-V_L\ge0 .
 \end{aligned}                                                    \tag{C2}
$$
Indeed, the derivative of the discounted potential plus the instantaneous
discounted cost equals the discount factor times
$(1-y-z)T_0+yT_y+zT_z$. We justify passage to infinite time below.

Set
$$
 \begin{aligned}
 d&=1-1/b,& \kappa&=b(1-\gamma),&
 p&=((1-\kappa)/\gamma)^{1/\kappa},\\
 A&=1-p,&D&=p^{1-\kappa},& B&=bD,\\
 R&=bq,&\eta&=1-R,&x_0&=c-B(c-d)=c-\eta D .
 \end{aligned}
$$
Here $5/3\le b<2$, $R<1$, $0.4<p<0.516$, $1<B<1.38$.
For the last two bounds use the endpoints in $b$ (checked in §5).
Indeed
$$
 b(\log p)'=-1/(1-\kappa)-\log p<0,\qquad b(\log B)'=-\log p>0
$$
since $-\log(1-\kappa)<\kappa/(1-\kappa)$.
We will use $A>B-1$ and $p/B=1-d/\gamma$.

First let $c\le G\le\gamma$. Put
$$
 m=\frac{L+(B-1)G}{B},\qquad
 t=\log\frac q{1-G},\qquad x=1-e^t(1-L),\qquad
 W(x)=\frac{c}{q}-\frac{\eta}{q}\left(\frac{c-x}{c-x_0}\right)^R
 \quad(x_0\le x\le c).
$$
For $L<G$, use these four pieces in order, with formulas agreeing at the
interfaces,
$$
 V(L,G)=
 \begin{cases}
 G^b H(L/G), & L\le AG,\\
 (b-1)(m/d)^b, & L\ge AG,\quad m\le d,\\
 b-1-b\log(b(1-m)), & m\ge d,\quad x\le x_0,\\
 bt+W(x), & x\ge x_0 ,
 \end{cases}
 \quad H(v)=\frac{\gamma^{1-b}}{1-\gamma}\,[1-(1-v)^\kappa].
                                                               \tag{C3}
$$
The first two pieces are homogeneous of degree $b$ and give equality
for the control $y=1$. The last two give equality for $z=1$. Under
that control $t$ decreases at unit rate and $x$ is the value of $L$
when $G$ reaches its barrier $c$. The choice of $W$ comes from following
$y=q,z=c$ on this barrier. For $G>\gamma$ use a homogeneous extension,
$$
                 V(L,G)=(G/\gamma)^b V(L\gamma/G,\gamma).         \tag{C4}
$$
Its derivatives scale like $f(G)$, motivating our weighted record.
No optimality claim for this potential is needed.

At $L=AG$, $m=dG/\gamma\le d$. Also $e^t(1-m)=(1-x+(B-1)q)/B$,
so at $x=x_0$ it equals $1-d$. In particular $x\ge x_0$ implies
$m\ge d$. Thus the pieces cover the stated region. The joins in (C3)
are continuously differentiable. At $L=AG$ both values equal
$(b-1)(G/\gamma)^b$ and both $L$ derivatives are
$(b/D)(G/\gamma)^{b-1}$, which also gives equality of the $G$ derivatives
by homogeneity. At $m=d$ the value and derivative in $m$ are
$b-1,b^2$. At $x=x_0$ the third piece has value $bt+b-1$
and derivative in $x$ at fixed $t$ equal to $b/D$.
These agree with $W(x_0)=b-1$ and $W'(x_0)=b/D$.

## 2. Checking the three controls

For the first two pieces $T_y=0$. On the first write $v=L/G$.
By convexity $vH'\ge H\ge b(1-G)H$, giving $T_0\ge0$.
Moreover
$$
 \frac{T_z}{b}
 =1-G^{b-1}\left[(1-G)H(v)+(1-v)H'(v)/b\right]
 =1-G^{b-1}\left[\gamma^{1-b}+(\gamma-G)H(v)\right]\ge0.
$$
Indeed $H(v)\le H(A)=(b-1)\gamma^{-b}$ and the tangent to
$G^{1-b}$ at $\gamma$ is a lower bound.

On the second piece write $v=m/d$. Then
$$
 T_0=bV\left(1-\frac{B-1}{L+(B-1)G}\right),\qquad
 T_z/b=1+(b-1)v^b-bv^{b-1}.
$$
These are nonnegative. Indeed $L\ge AG\ge(B-1)(1-G)$
since $G\ge c>1/2$ and $A>B-1$. The second expression has minimum zero at $v=1$.

For the last two pieces $T_z=0$ by differentiation, so
$T_0=V_L-b$ and $T_y=V_L+V_G-b(1+V)$. In the third,
$V_L=b/(B(1-m))\ge b/D$ and
$$
             T_y/b=m/(1-m)-V\ge0
$$
since the right hand side vanishes at $d$ and is nondecreasing thereafter.

In the last piece $V_L=e^t W'(x)\ge b/D$ since $R<1$. Use
$(c-x)W'=b(c-qW)$ to obtain
$$
 T_y/b=e^t(1+W)-1-bt-W\ge0 ,
$$
because $e^t-1\ge t$ and $W\ge b-1$.

For (C4), $T_y=0$. Writing $l=L\gamma/G$, for $j=0,z$ direct
differentiation gives
$$
 G(\gamma/G)^b T_j(L,G)=\gamma T_j(l,\gamma)
        +(1-\gamma)T_y(l,\gamma)+b(G-\gamma)V(l,\gamma)\ge0,
$$
using derivatives of (C3) on the right. This verifies (C2) everywhere
inside the pieces. At $G=\gamma$ the two values and tangential
derivatives match. Either formula can be used along a trajectory
at almost every time spent on that level since then $G'=0$.

To integrate the inequality with no issue at $L=G$, first multiply $z$
and $L$ by $1-\epsilon$ for $0<\epsilon<1$, keeping $G,y$ unchanged.
The resulting states stay in a compact part of $L<G$, where the
potential is bounded and Lipschitz. If the integral in (C1) is infinite
we are done. Otherwise the terminal discounted potential vanishes.
Indeed either the discount goes to zero or $z$ is integrable, in which
case $L\to0$ and $V(0,G)=0$. Integrate (C2) and pass to
$\epsilon\downarrow0$. This gives the lower bound $V(c,G(0))$, using
the continuous value of the last piece of (C3) at $(c,c)$.

## 3. Minimizing at the initial time

When $L=c,\ G\le\gamma$, we have $m\ge c>d$ and only the last
two pieces of (C3) occur. The third is increasing in $G$, so one can
minimize over the last piece alone. There $c-x=q(e^t-1)$ lies between
$0$ and $\eta D$. Put $u=(c-x)/(\eta D)$ and $K=D/q$. Thus $q(V-1)$
is bounded below by the minimum on $[0,1]$ of
$$
 F(u)=1-2q + R\log(1+\eta Ku)-\eta u^R .                         \tag{C5}
$$
It occurs at the unique $0<u<1$ solving
$$
                u^\eta-\eta u=1/K=q/D .                         \tag{C6}
$$
Indeed the left side increases from zero to $R>1/K$ and its difference
from $1/K$ has the sign of $F'$. The minimizer depends smoothly on
the parameters. Write $w=u^R$, $J=\log(1+\eta Ku)$. At the minimizer
$Ku/(1+\eta Ku)=w$, so $J=-\log(1-\eta w)$.

When $G>\gamma$, (C4) gives $V(c,G)/f(G)=cV(l,\gamma)/l$ where
$l=c\gamma/G\ge c\gamma$. The function $L\mapsto V(L,\gamma)$ is
convex, as each piece of (C3) is convex in $L$, with matching slopes,
and it starts at zero. Thus
$$
 \frac{V(c,G)}{f(G)}
 \ \ge\ \frac{V(c\gamma,\gamma)}{\gamma}
 \ \ge\ \frac{b-1}{\gamma}+\frac bD (p-q)=:T.                   \tag{C7}
$$
The second bound takes the tangent at $L=A\gamma$.
It remains to show $\min F>0$ and $T>1$.

## 4. Reduction to one endpoint

Both tests improve as $b$ increases with $q$ fixed. Differentiating
(C5) at its minimizer and using $b(\log B)'=-\log p$ gives
$$
       F_b=q[J+\eta w(-\log p-\log u)]>0.
$$
Using $p/D=(1-\kappa)/\gamma$ in (C7) gives
$$
       T_b=[2p-q(2+\log p)]/D>0 .
$$
Indeed the numerator as a function of $p>0$ has minimum
$q(-1-\log(q/2))>0$. It suffices to take $b=1/[2(1-\sqrt q)]$, where
$db/dq=b^2/\sqrt q$. At fixed $b$ the partial derivative of $F$ in $q$
is $-2+b[J-\eta w\log u]$, so the derivative of the minimum along this
curve is
$$
 -2+(b+b^2\sqrt q)(J-\eta w\log u)-b^2\sqrt q\,\eta w\log p<0.
$$
For the sign use $0.49\le q\le0.4982$, $b<1.7$, $R>0.816$,
$\eta<0.184$, $-\log p<1$, $J\le\eta/R$ and $-w\log u\le1/(eR)$.
For $T$ the derivative along the curve is
$$
            \frac bD \left[-1+\frac b{\sqrt q}(2p-q(2+\log p))\right]<0.
$$
The expression $2p-q(2+\log p)$ increases in $p$ and decreases in $q$
on our range. Its upper bound at $p=0.516,\ q=0.49$ is less than $0.38$.
Both tests therefore reduce to $q=0.4982$.

## 5. Arithmetic

At this endpoint decrease $b$ to $1.6997$, permissible by monotonicity
(the bound on $b$ follows by squaring). Then $\eta=0.15320946$ and
$$
 0.501947<p<0.501949,\quad 0.708341<D<0.708343,\quad
 0.70333<q/D<0.70334 .
$$
These give $T>1.00006$. Also
$e^{-2.129}<0.119$ and $e^{-2.129\eta}>0.72167$.
Thus the left side of (C6) at $0.119$ exceeds
$0.72167-0.119\eta>0.70334$, giving $u<0.119$. It follows that
$X=\eta w=\eta u/(q/D+\eta u)<0.02527$. Finally
$$
 F(u)=0.0036-R\log(1-X)-X
 \ \ge\ 0.0036-\eta X+ R (X^2/2+X^3/3)>0.
$$
The polynomial is decreasing through $0.02527$ and positive there.

For the rough bounds in §1 the endpoints $b=5/3,2$ give respectively
$0.514<p<0.516,\ 1.18<B<1.20$ and
$0.4001<p<0.401,\ 1.37<B<1.38$.
All the rounded inequalities here can be verified with rational arithmetic.
For the logarithms of $x=(1-\kappa)/\gamma$ and $x=0.516$ use
$2\sum_{j=0}^{11} v^{2j+1}/(2j+1)$ with $v=(x-1)/(x+1)$ and absolute
error at most $2|v|^{25}/(25(1-v^2))$. For exponentials with arguments
of magnitude at most $2.13$ use the Taylor polynomial through degree 18
with error at most $2(2.13)^{19}/19!$. This proves (C1).
