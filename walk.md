# From the two signals to a path of the walk

The comparison here applies to any deterministic masks of the given sizes whose L labels in each mask form an interval in L order (the empty interval is allowed). We only need this property on labels at most $N$ in masks used after initialization. The [construction](switches.md) has it. Fix the positive constant $\lambda\le1$ there first, then take $N$ sufficiently large. None of the estimates below depends on future switch times.

Write $X_i$ for the signs of the actual walk. Use the same linear recursion for the references $z_i,w_i$ after $N$,
$$
 z_{n+1}=\frac a{k_n}\sum_{i\in A_n}z_i,\qquad
 w_{n+1}=\frac a{k_n}\sum_{i\in A_n}w_i .
$$
Through $N$ take $z=1,w=1$ on H and $z=\lambda,w=-\lambda$ on L. Set $Z_n=\sum_{i\le n}z_i$, $W_n=\sum_{i\le n}w_i$.

## A uniform lower scale

There is a $\tau\in(1/2,1)$ for which
$$
 \frac{a}{c}\frac{1-(1-c)^\tau}{\tau}>1.
$$
This follows at $1/2$ from the strict lower bound on $a$, and then by continuity. As in the recent-window comparison of [Zhang and Cui, §11](https://github.com/DelicateNorman/majority-memory/blob/2e06149adefa9ec2960ca77488463b576cc80ac3/proof.md), $z_i\ge\lambda i^{\tau-1}$ for every $i$. Indeed the decreasing power is minimized in sum by taking the most recent $k_n$ indices. The ratio of that update to the next power tends by Riemann summation to the displayed number, so for $n\ge N$ induction applies. In particular $Z_n\ge\lambda n^\tau$.

## A positive probability event

Through $N$ prescribe $X_i=1$ on H. Among the first $j$ labels of L prescribe exactly $\lfloor j(1-\lambda)/2\rfloor$ plus signs by successive differences. This makes the discrepancy from $w$ on any interval of L at most two in absolute value. The prescribed finite prefix has positive probability since both sign probabilities are bounded below by $(1-a)/2$.

Condition on that prefix. For $i>N$ set $\xi_i=X_i-\mathbb E[X_i\mid X_1,\ldots,X_{i-1}]$. These are martingale differences bounded by two. Choose $\eta,\delta>0$ with $1/2+\eta<\tau-\delta$. Simultaneously for all $n\ge N$ require
$$
 \left|\sum_{i\in B,\ i>N}\xi_i\right|\le n^{1/2+\eta}
 \quad\text{for } B=A_n,\ [1,n].
$$
The masks are fixed. Azuma's inequality applied with the corresponding deterministic zero-one multipliers and the union bound give conditional failure probability at most $\sum_{n\ge N}4\exp(-n^{2\eta}/8)$, less than one for sufficiently large $N$.

## Error propagation

For $i>N$ let $e_i=X_i-\xi_i-w_i$, the error of the conditional mean. Put $\varepsilon=1/8$. On this event,
$$
 |e_i|\le \varepsilon z_i(1-i^{-\delta}) .
$$
To prove it by induction, the error at $n+1$ before multiplication by $a/k_n$ is bounded by
$$
 2+n^{1/2+\eta}+\varepsilon\sum_{i\in A_n}z_i(1-i^{-\delta}).
$$
Here we have extended the last, nonnegative sum through the prefix. The available slack is
$$
 \varepsilon\sum_{i\in A_n}z_i(i^{-\delta}-(n+1)^{-\delta})
 \ \ge\ C\varepsilon\lambda n^{\tau-\delta}.
$$
Indeed at least $cn/3$ selected labels have $i\le(1-c/2)n$ for all large $n$. This slack absorbs the first two terms uniformly after increasing $N$. The argument includes the first post-prefix step.

Summing, $|S_n-W_n|\le 2+n^{1/2+\eta}+\varepsilon Z_n\le Z_n/4$ for all sufficiently large $n$. At the infinitely many deterministic cut times of the construction $|W_n|\ge Z_n/2$ with alternating signs. This proves infinitely many returns to zero on the event above, of strictly positive unconditional probability.
