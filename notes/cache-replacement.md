# Caches with a replacement budget

In the [private-label cache overlap model](cache-rendezvous.md), suppose each cache holds $k$ distinct locations and each player may replace at most $r$ of them between successive days. The first full cache is freely chosen. Write $M_{n,k,r}$ for the optimal expected meeting day. If $k\to\infty$ and $k^2/n$ stays bounded, then along every sequence $1\le r\le k$,

$$
 M_{n,k,r}\sim 1+\frac{\exp(-k^2/n)}{1-\exp[-(2kr-r^2)/n]}.
$$

In particular, for $k=o(\sqrt n)$ the answer is $n/(2kr-r^2)$ to first order. One replacement per day gives $n/(2k-1)$ in this range. A first-in, first-out scan with occasional independent restarts attains the asymptotic bound.

**Proof.** Put $v=2kr-r^2$, $\lambda=k^2/n$, $\nu=v/n$, and suppose $\lambda\le L$ for fixed $L$. For fixed private schedules let $Z_d$ be the union of the first $d$ daily Cartesian products. Adjacent products overlap in at least $(k-r)^2$ pairs. Every row or column meets at most $k+(d-1)r$ distinct opposite labels, since this bounds the entire number of labels the other player has touched. Therefore

$$
 |Z_d|\le k^2+(d-1)v,\qquad \Delta(Z_d)\le k+(d-1)r.
$$

Fix $A>0$ and $D=\lceil A/\nu\rceil+1$. Throughout $1\le d\le D$, these bounds are $O_{A,L}(n)$ and $O_A(k+n/k)=o(n)$, respectively. Du's sparse forbidden-pair lemma gives survival at least $s_d-o(1)$ uniformly in the schedules and days, where $s_d=\exp[-\lambda-(d-1)\nu]$. Set $s_0=1$. The sum $F=\sum_{d\ge0}s_d$ equals the right side of the claimed formula and satisfies $F\ge e^{-L}/\nu$. Hence the accumulated approximation error $`D\,o(1)`$ is $o(F)$ for fixed $A,L$. The sum through $D-1$ misses at most $Fe^{-A}$ because $(D-1)\nu\ge A$. This gives $M_{n,k,r}/F\ge1-e^{-A}-o(1)$. [Du, Lemma 2.1](https://arxiv.org/html/2612.11388v1#S2)

For an upper bound draw an independent uniform private permutation and keep a sliding window of $k$ entries, advancing it by $r$ per day. It uses $k+(D-1)r=o(n)$ labels through day $D$, so no wrap is needed. Each label occurs on one interval of days on its player's side, and every ordered pair therefore occurs on an interval. Every previously tested ordered pair that recurs today also appeared yesterday. Each day after the first adds exactly $v$ tests. The same lemma now gives block survival $b=s_D+o(1)\le e^{-A}+o(1)$ and expected truncated block cost $a=\sum_{d=0}^{D-1}s_d+o(F)\le F+o(F)$.

After a failed block each player draws a fresh permutation and installs its initial window over $s=\lceil k/r\rceil$ transition days. On each transition day it replaces up to $r$ obsolete entries with missing members of the new window and holds the window once complete. The next clean block starts with that window. Disregarding meetings during transitions gives an upper bound. Conditional on any physical labeling and the previous clean blocks, the new permutations are private, uniform and independent, so each clean block has its original law. The transition cost satisfies $s\nu\le 2\lambda+\nu\le 3L$, and thus $s/F\le 3Le^L$. The renewal bound $(a+bs)/(1-b)$ gives

$$
 \limsup\frac{M_{n,k,r}}F\le \frac{1+3Le^L e^{-A}}{1-e^{-A}}.
$$

Letting $A$ increase in both bounds proves the formula.
