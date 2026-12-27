# Two growth exponents

Use the parameters in the [statement](README.md). Write $b=a/c$,
$\ell=c+g$, $h=1-\ell$, $\rho=g/\ell$, and
$$
 r=bh,\qquad s=b\ell(1-\rho^s),\qquad 0<s_-<s<s_+<r .
$$
Here $s$ denotes the positive root. Label $i$ by H if
$\lfloor hi\rfloor-\lfloor h(i-1)\rfloor=1$, and by L otherwise.
The L count through $n$ is $\lceil\ell n\rceil$. For all sufficiently
large $n$ there are fewer than $k_n$ H labels and at least $k_n$ L labels.

Let $z$ start with an arbitrary strictly positive finite prefix and thereafter obey
$z_{n+1}=(a/k_n)\sum_{i\in A_n}z_i$. Set
$Q_n=\sum_{i\le n,\,i\ {\rm L}} z_i$. All bounds apply also to any finite
part of the specified evolution. Constants in uniform bounds may depend
on the displayed parameters, including the two comparison exponents.

## 1. Rolling windows

Write $J_n$ for the most recent $k_n$ labels of L through $n$. These are
exactly the L labels on an interval ending at $n$ and starting at
$\rho n+O(1)$, by the counting formula above. For fixed $p>0$,
$$
 \frac{a}{k_n}\sum_{i\in J_n}i^{p-1}\bigg/(n+1)^{p-1}
 \longrightarrow b\ell\int_\rho^1 x^{p-1}\,dx
 = b\ell(1-\rho^p)/p . \tag{L1}
$$
This is a Riemann sum since the L count differs from $\ell$ times
length by at most two on every interval. The integral is strictly
decreasing in $p$, so for large $n$ the multiplier at $s_-$ exceeds one
and that at $s_+$ is below one.

Suppose that from a fixed time $T$ on, each step with $n+1$ in L uses
$A_n=J_n$. Then as $i,n$ grow,
$$
 c_T i^{s_--1}\le z_i\le C_T i^{s_+-1}\quad(i\ {\rm L}),\qquad
 c_T n^{s_-}\le Q_n\le C_T n^{s_+}. \tag{L2}
$$
Here $c_T>0$ and $C_T<\infty$ can depend on the starting history.
Indeed choose constants covering all finitely many initial L labels
until both inequalities from (L1) apply. Induct on the L updates and sum,
using the L count on $[n/2,n]$ for the lower bound. If a switch is
being planned, (L2) can be used for the indefinite continuation of
this rule. The H updates do not enter it.

## 2. Uniform bounds at a restart

Let $D>\ell/g$ be a fixed integer. Suppose $M$ is sufficiently large,
$Q_M\le X$, and on $M\le n<DM$ each L update uses some fixed collection
of H labels through $M$ of total mass $X$ and fills the remaining slots
from L. Starting at $DM$, let L use $J_n$. Then
$$
 Q_n\le C_D X (n/M)^{s_+}\qquad(n\ge M). \tag{L3}
$$
The constant is uniform in $M$, $X$, the history and the fixed collection.
In particular it applies when the collection is all H through a cut $U\le M$.
The condition $D>\ell/g$ also ensures that $J_{DM}$ consists entirely of
labels after $M$ because $\ell(D-1)>cD$. The same holds for all later $J_n$.

Here is the bound for a rolling window started at any sufficiently large
$T$, with arbitrary positive initial data through $T$,
$$
 Q_n\le C Q_T(n/T)^{s_+}\qquad(n\ge T). \tag{L4}
$$
For $T\le n\le K T$ and fixed integer $K>2/\rho$,
$Q_{n+1}\le(1+a/k_n)Q_n$. The product on this time range is bounded
by a constant depending only on the parameters and $K$. Thus for
$T<i\le KT$ in L,
$$
 z_i\le C_K Q_T/T
 \le C'_K Q_T T^{-s_+} i^{s_+-1}.
$$
For $n\ge KT$, $J_n$ uses only labels after $T$, so (L1) propagates the
last bound to every later L update. Summation gives (L4). During
the reset itself $X+Q_{n+1}\le(1+a/k_n)(X+Q_n)$, so $Q_n\le C_D X$
through $DM$. Apply (L4) at $T=DM$ to obtain (L3).

## 3. Complete active history in H

For a fixed cut $U$ (possibly zero), set
$P_n=\sum_{U<i\le n,\,i\ {\rm H}} z_i$ for $n\ge U$. Suppose every H
update in the interval under consideration uses all those active
labels and fills its other slots with L labels of total mass $B_n\le Q_n$.
Set $d_j=(a/k_j)\mathbf 1_{\{j+1\ {\rm H}\}}$, with $B_j=0$ at L steps.
Then for $n\ge m\ge U$ and $m$ sufficiently large,
$$
 \Pi_{m,n}=\prod_{j=m}^{n-1}(1+d_j)
          =(n/m)^r\exp(O(1/m)). \tag{L5}
$$
Indeed $a/k_j=b/j+O(j^{-2})$ and the partial sums of
$\mathbf 1_{\{j+1\ {\rm H}\}}-h$ over arbitrary intervals are bounded.
Summation by parts after taking logarithms gives (L5) uniformly in $n$.

The recurrence $P_{j+1}=(1+d_j)P_j+d_jB_j$ yields
$$
 \frac{P_n}{\Pi_{m,n}}
 = P_m+\sum_{j=m}^{n-1}\frac{d_j B_j}{\Pi_{m,j+1}} . \tag{L6}
$$
In particular, under (L3) and for $P_M>0$,
$$
 0\le \frac{P_n}{P_M\Pi_{M,n}}-1
 \le C_D\frac{X}{P_M}\qquad(n\ge M). \tag{L7}
$$
The identical estimate with $C$ and $Q_M$ in place of $C_D$ and $X$
holds under (L4) with $T=M$. This follows by bounding the sum in (L6)
by a constant times $X$ or $Q_M$ times
$\sum_{j\ge M}(j/M)^{s_+-r}/j$, uniformly bounded since $s_+<r$.

For a signed signal $w$ with $|w_i|\le z_i$ satisfying the same update,
(L6) also holds for the active sums of $w$ with their signed fills.
For either sign $\sigma$, if the active sum of $\sigma w$ at $M$ is
at least $(1-e)P_M$ with $e\ge0$, its later value is at least
$(1-e-2 C_D X/P_M)P_n$ under (L3). Indeed, apply (L6) to
$z-\sigma w$, whose fill is between zero and $2B_j$, and use
$P_n\ge P_M\Pi_{M,n}$. Again under (L4) the cost uses $C Q_M/P_M$.
