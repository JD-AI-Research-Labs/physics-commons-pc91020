# Making the changes of direction deterministic

Use the notation in the [statement](README.md) and the estimates in [lanes.md](lanes.md). Throughout, an H label is an index where $\lfloor hn\rfloor$ increases, and L denotes all the other labels. Whenever filling a mask with L labels, **take the newest available L labels**. The rule always specifies a subset of H first. There are fewer than $k_n$ H labels and more than $k_n$ L labels for all sufficiently large $n$. All references to updates at $n$ mean the creation of label $n+1$ using the history through $n$.

## Monitoring a sign

Use two deterministic sequences $z,w$. Through a large index $N$ put $z=w=1$ on H and $z=\lambda,w=-\lambda$ on L for a constant $0<\lambda\le1$ chosen below. Thereafter both sequences evolve by multiplying the sum on the mask by $a/k_n$. Thus $z>0$ and $|w|\le z$. The masks at $n<N$ can be the first $k_n$ labels. The initialization represents a comparison with an event of the walk as explained in [walk.md](walk.md).

For a set $B$ of labels, denote sums by $z(B),w(B)$ and measure the error from a desired sign $\sigma=\pm1$ by
$$
 d_\sigma(B)=1-\sigma w(B)/z(B).
$$
This belongs to $[0,2]$ for nonempty $B$. Unions of disjoint sets average errors with weights given by their masses. A new label has exactly the error of its mask. In particular any number of updates using only labels of error at most $e$ preserve that bound.

During ordinary operation, H updates select every H label **after** a cut $V$ and fill with L. At the outset $V=0$. L updates select L only. Write $P_n$ for the active H mass through $n$, $Q_n$ for all L mass through $n$, and $X$ for the fixed H mass through $V$. At an H update the error of the active H set, if already nonempty, increases by at most
$$
 \frac{2a}{k_n}\frac{Q_n}{P_n}.
 \tag{1}
$$
In fact the part of the update proportional to $P_n$ preserves its average error, and the part from L has error at most two. This estimate also applies while L is being restarted.

In the initial ordinary period, continued indefinitely for purposes of estimation,
$$
 P_n\ge C^{-1}N(n/N)^r,\quad Q_n\le C\lambda N(n/N)^{s_+}
 \qquad(n\ge N).
$$
The constants are independent of $N$ large and $\lambda$. Hence (1) summed over all times is at most $C_0\lambda$, since $s_+<r$. Choose $\lambda$ once so this is at most $1/32$. All L labels initially and during this period have zero error for sign $-1$.

## Induction hypothesis

At each stage consider continuing ordinary operation forever, as a deterministic test. For a sign $\sigma$ and error budget $e$ we require

* the limsup of the error for $\sigma$ of **all H through $n$** is at most $e$,
* every sufficiently late L label has error at most $e$ for $-\sigma$.

The growth estimates give $P_n\asymp n^r$, $Q_n=O(n^{s_+})$ for each such continuation. Constants here may depend on the fixed history. These claims hold initially with $\sigma=+1$ and $e=1/32$. At switch $j\ge1$ put $\epsilon=2^{-j-6}$. We will increase $e$ by at most $4\epsilon$, so it always stays below $1/8$.

## Freezing and restarting H

Choose a large integer $U$ on this continuation. It will be one of our observation times. The H mass through $U$, now called $X$, is $\asymp U^r$ and has error at most $e+\epsilon$ for $\sigma$. Since $Q_U=o(X)$, writing $W_U,Z_U$ for the signed and positive totals,
$$
 \sigma W_U\ge Z_U/2.
$$
Freeze **all** H through $U$ by setting the cut to $V=U$. For $U\le n<M$ continue ordinary operation with this new cut. All L updates still use only L and their continuation is unchanged. For sufficiently large $U$, every L label used from now until $M$ has error at most $e$ for $-\sigma$, because the oldest among the last $k_n$ L labels has index tending to infinity. Hence the new active H labels all have that error bound for $-\sigma$ as well.

Fix $s_-<s<s_+<r$ sufficiently close to $s$ that one can choose
$$
 2-s_-/r < v < r/s_+ .
$$
At $s_-=s_+=s$ the width is $(r-s)^2/(rs)>0$. Use $M=\lfloor U^v\rfloor$. The strict inequalities matter. We claim
$$
 Q_M=o(X),\qquad X=o(P_M) \qquad (U\to\infty).
 \tag{2}
$$
Here $P_M$ counts only H after $U$. The first follows from $Q_M=O(M^{s_+})$. For the second, each H update in $[U,2U)$ takes at least a constant times $U$ labels of L, all of index comparable to $U$. This uses $c>h$ and $\ell>c$. By the lower power bound of lanes.md each contributes at least a constant times $U^{s_- -1}$ before multiplying by $a/k_n$. There are order $U$ such H updates. Thus $P_{2U}\gtrsim U^{s_-}$, and the H product gives $P_M\gtrsim U^{s_-}(M/U)^r$. This dominates $U^r$ by the choice of $v$.

## Restarting L from the frozen labels

Fix once and for all an integer $D>\ell/g$. At each L update for $M\le n<DM$ take every H label through $U$ (mass $X$), then fill with the newest L labels. At $n\ge DM$ use only L for L updates as before. Throughout, H updates keep using all H **after** $U$ and fill with L.

During the restart the frozen set together with any selected L labels at most $M$ has error at most $e+\epsilon+2Q_M/X$ for $\sigma$. By induction the L labels created after $M$ obey that same bound since their addition to any such mask only averages errors. For every $n\ge DM$, the number of L labels in $(M,n]$ is at least $\ell(n-M)-1\ge k_n$ for large $M$. Therefore the same individual bound lasts indefinitely under ordinary operation. By (2) it is at most $e+2\epsilon$ for large $U$.

For the active H set, (1) summed from $M$ to infinity costs at most $C_D X/P_M$. Indeed $Q_M\le X$ and the uniform restart bound in lanes.md gives $Q_n\le C_D X(n/M)^{s_+}$, while $P_n\ge C^{-1}P_M(n/M)^r$. This is at most $\epsilon$ in total error increase for sufficiently large $U$. In the limsup over $n$ the frozen mass has zero fraction of all H. We have proved the induction hypothesis with sign $-\sigma$, cut $U$ and budget $e+4\epsilon$.

## Which masks are fixed?

All choices in this induction refer only to deterministic sequences. For example take the first integer $U$ after the preceding restart (and beyond $2N$ initially) with $M>2U$ satisfying the following tests, using the ordinary continuation up to $U$ and then the trial cut $V=U$ to compute $P_M$ and $Q_M$.

* The H error at $U$ is at most $e+\epsilon$ and $\sigma W_U\ge Z_U/2$.
* Every L label after $\lfloor gU/2\rfloor$ through $M$ has error at most $e$ for $-\sigma$. This includes every L parent at $U\le n<M$ because the first eligible rank exceeds $gn-1$ and a label index is no smaller than its rank.
* $2Q_M/X\le\epsilon$ and $C_D X/P_M\le\epsilon$, using any fixed upper-bound constant for the summed estimate just proved.

The tests hold for every sufficiently large candidate in that stage. Fix all constants before the recursion, increasing the initial index for the uniform estimates as necessary. This specifies an infinite deterministic array, with alternating signs of the total signal at the successive $U$'s. It only uses integer cuts, exact mask sizes and the reference recursions. No random outcomes enter these tests.
