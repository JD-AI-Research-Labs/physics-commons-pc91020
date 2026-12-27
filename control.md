# The two-variable bound

Let $0.503\le c\le0.51$, $q=1-c$ and $1/[2(1-\sqrt q)]<b<1/c$.
For measurable $y,z\ge0$ on $[0,\infty)$ with $y+z\le1$ let
$$
 L(u)=\int_0^\infty e^{-v}z(u+v)\,dv,\qquad
 G(u)=1-\int_0^\infty e^{-v}y(u+v)\,dv.
$$
Assume $L(0)=c$ and $G(u)\ge c$ everywhere. We prove
$$
        b\int_0^\infty z(u)\exp\left(-b\int_0^u y(v)\,dv\right)du
                 > 1 .                                           \tag{C1}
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
 T_z&=T_0+b-V_L\ge0 .
 \end{aligned}                                                    \tag{C2}
$$
Indeed, the derivative of the discounted potential plus the instantaneous
discounted cost equals the discount factor times
$(1-y-z)T_0+yT_y+zT_z$. We justify passage to infinite time below.

Set
$$
 d=1-1/b,\quad A=1-e^{-d},\quad B=b e^{-d},\quad
 R=bq,\quad \eta=1-R,\quad
 x_0=c-B(c-d)=c-\eta e^{-d}.
$$
Thus $1<b<2$, $B>1$ by $\log b>d$, and $R<1$.
Write $m=(L+(B-1)G)/B$.
For $G<1$ put $t=\log(q/(1-G))$, $x=1-e^t(1-L)$.
When $G=1$ and $L<1$ use $x=-\infty$ in the cases below. Define
$$
 W(x)=\frac{c}{q}-\frac{\eta}{q}
                \left(\frac{c-x}{c-x_0}\right)^R
                           \qquad(x_0\le x\le c).
$$

For $L<G$, use these four pieces in order, with formulas agreeing at the
interfaces,
$$
 V(L,G)=
 \begin{cases}
 -b G^b\log(1-L/G), & L\le AG,\\
 (b-1)(m/d)^b, & L\ge AG,\quad m\le d,\\
 b-1-b\log(b(1-m)), & m\ge d,\quad x\le x_0,\\
 bt+W(x), & x\ge x_0 .
 \end{cases}                                                       \tag{C3}
$$
To explain the design, the first two pieces are homogeneous of degree
$b$ and give equality for the control $y=1$. The last two give equality
for $z=1$. Under that control $t$ decreases at unit rate and $x$ is
the value of $L$ when $G$ reaches its barrier $c$. The choice of $W$
comes from following $y=q,z=c$ on this barrier. No optimality claim for
the bound is needed.

At $L=AG$, $m=dG\le d$. When $G<1$ one has
$e^t(1-m)=(1-x+(B-1)q)/B$, so at $x=x_0$ it equals $1-d$.
In particular $x\ge x_0$ implies $m\ge d$. Thus the pieces cover the
stated region. The joins are continuously differentiable.
At $L=AG$, both values equal $(b-1)G^b$ and both $L$ derivatives
are $b G^{b-1}e^d$, which also gives equality of the $G$ derivatives
by homogeneity. At $m=d$ the value and derivative in $m$ are
$b-1,b^2$. At $x=x_0$, the third piece has value $bt+b-1$
and derivative in $x$ at fixed $t$ equal to $b e^d$.
These agree with $W(x_0)=b-1$ and $W'(x_0)=b e^d$.

## 2. Checking the three controls

For the first two pieces $T_y=0$. On the first write $w=-\log(1-L/G)$,
so $0\le w\le d$. Then
$$
 T_0=bG^{b-1}(e^w-1-b(1-G)w)\ge0,\quad
 T_z/b=1-G^{b-1}(1+b w-bG w)\ge0.
$$
For the first inequality use $b(1-G)\le R<1$.
For the second, the subtracted quantity is increasing in $G$ up to one
at fixed $w$, since the sign of its derivative is that of
$(b-1)(1+bw)-b^2 G w\ge b-1-bw\ge0$.

On the second piece write $v=m/d$. Then
$$
 T_0=bV\left(1-\frac{B-1}{L+(B-1)G}\right),\qquad
 T_z/b=1+(b-1)v^b-bv^{b-1}.
$$
These are nonnegative. Indeed $L\ge AG\ge(B-1)(1-G)$
since $G\ge c>1/2$ and $A\ge B-1$ by
$2e^d\ge 2(1+d)\ge b+1$. The second expression has minimum zero at $v=1$.

For the last two pieces $T_z=0$ by differentiation, so
$T_0=V_L-b$ and $T_y=V_L+V_G-b(1+V)$. In the third,
$V_L=b/(B(1-m))\ge b e^d$ and
$$
             T_y/b=m/(1-m)-V\ge0
$$
since the right hand side vanishes at $d$ and is nondecreasing thereafter.

In the last piece $V_L=e^t W'(x)\ge b e^d$ since $R<1$. Use
$(c-x)W'=b(c-qW)$ to obtain
$$
 T_y/b=e^t(1+W)-1-bt-W\ge0 ,
$$
because $e^t-1\ge t$ and $W\ge b-1$.
This completes (C2).

To integrate the inequality with no issue at $L=G$, first multiply $z$
and $L$ by $1-\epsilon$ for $0<\epsilon<1$, keeping $G,y$ unchanged.
The resulting states stay in a compact part of $L<G$, where the
potential is bounded and continuously differentiable up to the allowed
sides. If the integral in (C1) is infinite we are done. Otherwise the
terminal discounted potential vanishes along a sequence. Indeed, either
the discount goes to zero or $z$ is integrable, in which case $L\to0$
and $V(0,G)=0$. Integrate (C2) and pass to $\epsilon\downarrow0$.
This gives the lower bound $V(c,G(0))$, using the continuous value of
the last piece at $(c,c)$.

## 3. Minimizing at the initial time

When $L=c$, $m\ge c>d$ and only the last two pieces occur. The third is
increasing in $G$, so one can minimize over the last piece alone.
There $c-x=q(e^t-1)$ ranges from $0$ to $\eta e^{-d}$. Put
$u=(c-x)/(\eta e^{-d})$ and $K=e^{-d}/q$. The minimum of $q(V-1)$
is the minimum on $[0,1]$ of
$$
 F(u)=1-2q + R\log(1+\eta Ku)-\eta u^R .                         \tag{C4}
$$
It occurs at the unique $0<u<1$ solving
$$
                u^\eta-\eta u=1/K=q e^d .                        \tag{C5}
$$
Indeed the left side increases from zero to $R>1/K$ and its difference
from $1/K$ has the sign of $F'$. The minimizer depends smoothly on
the parameters. Write $w=u^R$, $J=\log(1+\eta Ku)$. At the minimizer
$Ku/(1+\eta Ku)=w$, so $J=-\log(1-\eta w)$.

The minimum increases with $b$ for fixed $q$. Taking the partial
derivative at the minimizer gives
$$
                F_b=q[J+\eta w(d-\log u)]>0 .
$$
It therefore suffices to take $b=1/[2(1-\sqrt q)]$, where
$db/dq=b^2/\sqrt q$. At fixed $b$ the partial derivative in $q$ is
$-2+b[J-\eta w\log u]$, so the derivative of the minimum along this
curve is
$$
 -2+(b+b^2\sqrt q)(J-\eta w\log u)+b^2\sqrt q\,\eta w d<0.
$$
For the sign use $0.49\le q\le0.497$, $b<1.7$, $R>0.816$,
$\eta<0.184$, $d<0.42$, $J\le\eta/R$ and $-w\log u\le1/(eR)$.
This leaves just the endpoint $q=0.497$.

For a short rational check decrease $b$ there to $1.6948$, permissible
by monotonicity (the bound on $b$ at the endpoint follows by squaring).
Then $\eta=0.1576844$ and
$$
 0.7488<q e^d<0.7489,\qquad e^{-1.556}<0.211,\qquad
 e^{-1.556\eta}>0.7824.
$$
Each follows by summing the exponential through degree 14 with error
at most $2(1.56)^{15}/15!$. Thus the left side of (C5) at $0.211$
exceeds $0.7824-0.211\eta>0.7489$, so $u<0.211$. It follows that
$X=\eta w=\eta u/(q e^d+\eta u)<0.0426$. Finally
$$
 F(u)=0.006-R\log(1-X)-X
 \ \ge\ 0.006-\eta X+ R X^2/2>0,
$$
where the quadratic is decreasing through $0.0426$ and positive there.
This proves (C1).
