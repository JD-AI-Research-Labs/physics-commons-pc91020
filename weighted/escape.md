# Escape for every array from 50.18 percent

Let $0.5018\le c<3/4$, $(1+\sqrt{1-c})/2<a<1$. Then **every**
deterministic array as in [PC-91020](../README.md) has $|S_n|\to\infty$
almost surely. This holds even with $1\le k_n\le n$ and $k_n/n\to c$.
More precisely $S_n$ divided by a deterministic sequence growing at least
as $n^\tau$ for some $\tau>1/2$ converges almost surely to an atomless
random variable.

We build on [Qian, contribution #10033](https://github.com/OpenRSI-Foundation/physics-commons/issues/10033)
and [Zhang and Cui, proposal #9140](https://github.com/OpenRSI-Foundation/physics-commons/issues/9140).
Qian already obtains the theorem from $0.51$ and also below this value
under an extra inequality on the parameters. We prove a new deterministic
regularity bound using all earlier mask sizes. The key distinction is
between the selected indices at one time and the indices that were needed
to generate large masses during the preceding history.

## 1. A continuum constraint at a putative small record

Put $b=a/c$ and $q=1-c$. Start with $z_1=1$ and define
$$
 Z_n=\sum_{i\le n}z_i,\qquad
 p_n=\frac{\sum_{i\in A_n}z_i}{Z_n},\qquad
 z_{n+1}=\frac{a}{k_n}p_n Z_n .
$$
We will show $\inf_n p_n>0$. Suppose otherwise. In order to give
more weight to records formed after very few large updates, let
$$
 \gamma=0.706,\quad f(G)=\max\{1,(G/\gamma)^{b-1}\}\quad(0\le G\le1),
 \qquad
 \phi(v)=3\int_{1/3}^{2/3}{\bf1}_{\{v\le\alpha\}}\,d\alpha .
$$
For each $n$ such that $p_n<1$ put
$$
 G_n=1-\frac1n\sum_{i=1}^n
           \phi\left(\frac{\log p_{i-1}}{\log p_n}\right),
 \qquad p_0=1 .
$$
If $p_n=1$, put $G_n=0$. Take successive new minima of
$p_N/f(G_N)$, which tend to zero since $f$ is bounded above and below by
positive constants. All limits below are along subsequences of these
records. Since $k_n/n\to c$, for each fixed $\epsilon>0$ the product
formula $Z_{j+1}/Z_j=1+(a/k_j)p_j$ gives $Z_i\ge c_\epsilon Z_N$
on $[\epsilon N,N]$ with $c_\epsilon>0$.

Use the unit interval with mesh cells $((i-1)/N,i/N]$. Mark the cells
of $A_N$ by an indicator $m_N$. For $1/3\le\alpha\le2/3$ set
$$
 Y_N^\alpha(i)={\bf1}_{\{p_{i-1}\ge p_N^\alpha\}},\qquad
 Y_N=3\int_{1/3}^{2/3}Y_N^\alpha\,d\alpha .
$$
Thus the average uses precisely the cutoffs in the definition of $G_N$.
Pass to limits of $m_N$ and $Y_N^\alpha$ for rational
$\alpha$ via uniform convergence of their primitives, possible by
equicontinuity and diagonal extraction. The limiting densities lie in
$[0,1]$. The latter family is ordered in $\alpha$. Except at a countable
set of $\alpha$ the left and right limits of the **total integral**
agree. By ordering the same then holds for the whole primitive.
Consequently $Y_N^\alpha$ has limiting density $Y^\alpha$ in this sense
for almost every $\alpha$. The averaged functions $Y_N$ also have a
limit in the same sense by bounded convergence and equicontinuity.
Denote the limits of $m_N,Y_N$ by $m,Y$. We have
$$
 \int_0^1 m=c,\qquad m+Y\le1\quad\text{a.e.}                       \tag{E1}
$$
In fact any cell $i$ above $\epsilon N$ with $Y_N^\alpha(i)=1$ has
$z_i\ge c'_\epsilon Z_N p_N^\alpha/N$ for large $N$. The mass selected
by $A_N$ is only $p_N Z_N$, so even with $\alpha=2/3$ the overlap has
vanishing length by letting $\epsilon$ decrease.

We claim the additional constraint
$$
                 \int_0^x Y(t)\,dt\le qx\qquad(0\le x\le1).        \tag{E2}
$$
First take any interior continuity parameter $\alpha$ as above. Then (E1)
also holds for $Y^\alpha$. On a compact subinterval of the open set where
$\int_0^x Y^\alpha(t)\,dt> qx$, the excess has a positive minimum.
At each update $j$ with $j/N$ in this interval the mask $A_j$ must contain
at least $\delta N$ cells with $Y_N^\alpha(i)=1$ and indices greater than
$\delta N$ for some $\delta>0$. This follows by uniform convergence of the
primitives since only $qj+o(N)$ indices can be excluded. Hence $p_j\ge
c''_\delta p_N^\alpha$. For every fixed rational $\alpha'>\alpha$ the
cell $j+1$ now has $Y_N^{\alpha'}(j+1)=1$ for all large $N$. Taking
limits and then $\alpha'\downarrow\alpha$ proves $Y^\alpha=1$ almost
everywhere on the open set. The excess would therefore grow with slope
$1-q$ up to $1$, in contradiction with (E1). Average over $\alpha$
to obtain (E2).

For $0<x\le1$ write $\bar G(x)=1-x^{-1}\int_0^x Y(t)\,dt$.
Then $G_N\to\bar G(1)$. Uniformly for $\epsilon N<i\le N$,
$$
 p_{i-1}\ \ge\ \frac{p_N}{f(G_N)}\big[f(\bar G(i/N))-o(1)\big].
$$
Indeed when $p_{i-1}\ge p_N\max f$ this is immediate. Otherwise
$|\log p_{i-1}-\log p_N|$ is bounded since the record gives also
$p_{i-1}\ge p_N/\max f$. Replacing $\log p_{i-1}$ by $\log p_N$ in
the definition of $G_{i-1}$ changes each term by $o(1)$ uniformly, since
$\phi$ is Lipschitz and constant beyond $2/3$. Thus $G_{i-1}$ is within
$o(1)$ of $\bar G(i/N)$ by uniform convergence of the primitives.
The record property proves the bound.

On the same range of $i$ the product formula gives uniformly
$$
 \frac{Z_{i-1}}{Z_N}\ge
 \exp\left(-b\int_{i/N}^1 Y(t)\frac{dt}{t}-o(1)\right).
$$
Indeed $p_j\le Y_N(j+1)+p_N^{1/3}$, and integration against $1/t$
on the compact subinterval preserves uniform convergence of the
primitives by partial integration. Sum the resulting lower bounds on
$z_i$ over $A_N$ above $\epsilon N$, divide by $p_N Z_N/f(G_N)$ and
take the limit. The limit integrand multiplying $m_N$ is continuous
there. Finally decrease $\epsilon$ to zero to obtain
$$
       b\int_0^1 m(x) f(\bar G(x))
          \exp\left(-b\int_x^1Y(t)\frac{dt}{t}\right)
                 \frac{dx}{x}\le f(\bar G(1)).                  \tag{E3}
$$

## 2. The contradiction and the stochastic conclusion

In backward time $u=-\log x$ set $z(u)=m(e^{-u})$ and $y(u)=Y(e^{-u})$,
where $z(u)$ denotes a continuum control distinct from the masses $z_i$.
Then $y,z\ge0$, $y+z\le1$. The discounted densities
$$
 L(u)=\int_0^\infty e^{-v}z(u+v)\,dv,\qquad
 G(u)=1-\int_0^\infty e^{-v}y(u+v)\,dv
$$
satisfy $L(0)=c$ and $G(u)=\bar G(e^{-u})\ge c$ for all $u$ by (E1)–(E2).
For $0.5018\le c\le0.51$ the [two-variable bound](control.md) gives
$$
     b\int_0^\infty z(u) f(G(u))\exp\left(-b\int_0^u y(v)\,dv\right)du>f(G(0)) ,
$$
contradicting (E3). This proves $\inf_n p_n>0$ throughout the new range.

We specify the interface with
[Qian's proof, §§1–4](https://github.com/QingyunQian/OpenProblemHunter/blob/21d9aab9fbd3a370568a6765627531a365a94459/problems/PC-091020/proof.md).
For the remaining $0.51\le c<3/4$ use that result directly. In the new
range the positive infimum just proved and $k_n/n\to c$ imply
$d_0\le nz_{n+1}/Z_n\le B$ with some $0<d_0<1<B$ at **every** $n$.
The subset induction in Qian §1 (originating in
[Zhang and Cui §3](https://github.com/DelicateNorman/majority-memory/blob/2e06149adefa9ec2960ca77488463b576cc80ac3/proof.md))
thus gives the other half of Qian (2), namely
$$
 \frac{z(I)}{Z_n}\le B\left(\frac{1-d_0}{B-d_0}\right)^{1-d_0}
           \left(\frac{|I|}{n}\right)^{d_0},\qquad I\subseteq[1,n],
$$
where $z(I)$ denotes the sum on $I$. The induction can start at $n=1$.
Also $Z_n\gtrsim n^\tau$ for some $\tau>1/2$. Indeed for $\tau$ just
above $1/2$ the update multiplier of $i^{\tau-1}$ on the newest $k_n$
indices tends to $b(1-q^\tau)/\tau>1$, and any other choice gives
at least that sum. Start a small multiple of the power below the finite
initial values and induct.

These are exactly the deterministic hypotheses used after Qian §1.
For clarity, §2 couples backward jumps weighted by the $z_i$ upon first
crossing an index cut, using (2) and the strict cardinality majority.
Section 3 obtains polynomial forgetting for ratios of responses. Section 4
uses the separate growth exponent $\tau$ to pass to the innovation series
for $S_n/Z_n$, and obtains an atomless limit by a conditional
second- and fourth-moment argument. Those sections require no lower bound
of $1/2$ on $d_0$ and use the initialization only through the stated
estimates and the recursion at late times. They therefore give the claimed
conclusion with this $Z_n$.
