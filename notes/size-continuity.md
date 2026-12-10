# How the mean changes with the number of cafés

Du asks whether the normalized optimal meeting day $a_n=M_n/n$ converges. The finite-size comparison below gives a modulus of continuity across nearby sizes. It implies that subsequential limits form a closed interval and reduces convergence to any sequence of sizes whose successive ratios tend to one. A dilation argument proves convergence for the unrestricted game. There is also a one-sided rate for approach to the limit from below. [Du, §§7, 14](https://arxiv.org/html/2612.11388v1#S7) · [Dilation proof](asymptotic-limit.md) · [Finite-size rate](finite-size-rate.md)

## A comparison in both directions

Let $V_{n,H}$ be the optimal mean of the meeting day $\tau$ capped at $H$. For $2\le n\le N$, write $r=n/N$. Then

$$
 V_{N,H}-V_{n,H}\le H(1-r),\qquad
 V_{n,H}-V_{N,H}\le H(1-r^2).
$$

Use private label sets on the two sides and a uniform matching between them. Each player may first uniformly permute their own schedule's labels. The physical actions then have the required symmetry, and the two private schedules are independent. For a coupled pair of games, sample a uniform matching on the two sets of $N$ labels. Retain all matched pairs whose ends are both in the first $n$ labels on their respective sides. Complete the retained partial matching uniformly to a bijection on these $n$ labels. By invariance under independent permutations of the two small label sets the completed match is uniform. All these choices are independent of the original private schedules.

*From small to large.* Play the small schedule on the first $n$ private labels of the large game. Equivalently each player chooses a private uniform injection into the physical cafés. Conditional on the completed small matching, its retained edges are exchangeable. The number retained has the same law for every completion, by symmetry, and has expectation $n^2/N$. Thus each edge of the completion was retained with probability $r$, conditional on the complete matching. The first virtual meeting edge by time $H$ depends only on that matching and the schedules. When it is retained, the physical players meet by the same time. A lost meeting can increase the capped cost by at most $H$.

*From large to small.* Randomly permute each player's virtual $N$ labels independently before examining their schedules. On the small graph, realize the first $n$ labels by the physical cafés and send every other virtual label to the first café in that private list. Use the completed small matching as the relative physical labeling. It is uniform and independent of both virtual schedules. Conditional on the time of the first virtual meeting, its left and right endpoint labels are jointly uniform on the $N^2$ possible pairs: the entire sampled game is invariant under independent permutations of the two large alphabets, including the corresponding permutation of the matching. Therefore with probability $r^2$ both endpoints are retained; in that event the first virtual meeting survives on the smaller graph. Extra physical coincidences can only help. Taking infima proves both inequalities.

## Passing from capped to unrestricted time

Uniform independent choices on every day give mean $n$ from any past history. For $H\ge2$, a minimizing capped schedule has survival probability $b$ after $H-1$ visits. Its projection to horizon $H-1$ costs $V_{n,H}-b$, so $b\le V_{n,H}-V_{n,H-1}$. Restarting with uniform choices at that point costs $V_{n,H}+(n-1)b$. Rearranging and iterating from $V_{n,1}=1$ gives

$$
0\le M_n-V_{n,H}\le(n-1)(1-1/n)^{H-1}.
$$

For $d=1-r>0$ we obtain $|M_N-M_n|\le 2Hd+N\exp(-(H-1)/N)$. As $M_n\le n$, dividing by $N$ and changing the smaller denominator adds at most $d$. Taking $H=1+\lceil N\log(1/d)\rceil$ gives

$$
|a_N-a_n|\le d\bigl(2+2\log(1/d)+4/N\bigr).
$$

In particular adjacent normalized values differ by $O(\log n/n)$. The bounded sequence has a liminf and a limsup. If they differ, every intermediate level is crossed arbitrarily late with a step tending to zero, giving a subsequence tending to that level. This proves the interval assertion. If $n_{j+1}/n_j\to1$, every integer in $[n_j,n_{j+1}]$ has normalized value within $o(1)$ of $a_{n_j}$ uniformly. Consequently convergence along such a subsequence implies convergence of the entire sequence.
