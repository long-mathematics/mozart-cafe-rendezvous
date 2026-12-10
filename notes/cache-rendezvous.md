# Rendezvous with caches of capacity k

Two players each choose a set of $k$ distinct cafés on every day. The first day on which their physical sets intersect is the meeting day. The players have private names related by a fixed uniform random permutation, share a clock, and sample their private schedules independently from one common law. They may replace any number of cached cafés in a day. Write $M_{n,k}$ for the infimum of the expected meeting day. The ordinary game is $M_{n,1}=M_n$.

The useful cache statistic is the set of *distinct* tests made against each waiting café. A revisit to a café already tested against that same target gives no new information. In stationary LRU, the same popularity vector drives both the recency stack and the next request. For independent visits in the one-slot rendezvous model, the relative labeling instead permutes the two popularity profiles. The final section quantifies the resulting cost of nonuniform popularity. [Stationary LRU](https://hexagonmath.org/2612.00064v1) · [Majorization for private references](caching.md#independent-requests-and-private-popularity)

## Fixed capacity

**Theorem 1.** For every fixed $k$, the limit $c_k=\lim_{n\to\infty}M_{n,k}/n$ exists. With $a=1-e^{-k}$ and $r_*=(\sqrt{a^2+4a/[k(k+1)]}-a)/2$, it satisfies

$$
\frac{k}{k+1}\ \le\ k^2 c_k\ \le\ \frac{k}{k+1}+kr_*\ <\ 1.
$$

**Existence.** For fixed private set words, list the $k^2$ ordered pairs in each day's Cartesian product in lexicographic order of their two private indices. The permutation survives the day exactly when it avoids every listed pair. In the first flattened word each member of the locally ordered cache is repeated $k$ times. The second word cycles its locally ordered cache $k$ times. This lists every pair once. Each occurrence of a label in a cache contributes $k$ occurrences in its flattened word. At horizon $H=\lfloor Kn\rfloor$, declare that label frequent when $k$ times the number of its appearances exceeds $n^{2/3}$. Du's uniform formula applies with horizon parameter $k^2 K$ (or any larger fixed bound). In the product from that formula, $b_i,c_j$ count distinct rare targets exposed to an opposite frequent label, and $z$ counts all distinct rare–rare pairs. The flattening serves only to evaluate the probability of a fixed pair of words. [Du, Lemma 2.2](https://arxiv.org/html/2612.11388v1#S2)

Dilate a base game on $m$ cafés to $N$ with $q=\lfloor N/m\rfloor$ clones per base label. On subday $s$ of a base day, replace each frequent member of the current cache by its anchor and each rare member by clone $s$ in its own group. The cache still contains $k$ distinct cafés. At the end of each block all the distinct counts are exactly multiplied by $q$, including those from simultaneous pairs within a set. For fixed $m,H$ and large $N$, the frequent anchors and rare clones have the claimed classifications. The block-boundary comparison of the singleton proof follows, with an error tending to zero as $m$ tends to infinity at fixed $K,k$. After the prefix, fresh uniform caches have constant daily success probability

$$
h_{n,k}=1-\frac{\binom{n-k}{k}}{\binom nk}
$$

with the convention that the numerator is zero when $2k>n$. Their mean $1/h_{n,k}$ is at most $n$, since even the first elements of two independent uniform ordered caches meet with probability $1/n$. Thus the very same tail-sum and truncation argument proves convergence. [Dilation and tail bound](asymptotic-limit.md)

**Lower bound.** Fix private schedules through $d$ days and write $x=k^2d/n$. Each mixed coverage fraction $u=b_i/n$ or $c_j/n$ is at most $kd/n=x/k$. Moreover $\sum u+z/n\le x$, since every term counts distinct pairs charged to at least one of the $k^2d$ tests. For $0<x<k$, concavity of $\log(1-u)$ gives $\log(1-u)\ge u\log(1-x/k)/(x/k)$, and $-1\ge\log(1-x/k)/(x/k)$. Hence the distinct-test survival expression is at least $(1-x/k)^k$. The error in Du's formula is uniform through $\lfloor n/k\rfloor$ days. Integrating the lower envelope over $0\le x\le k$ in the tail sum gives $`k^2c_k\ge\int_0^k(1-x/k)^k\,dx=k/(k+1)`$.

**Upper bound.** Use fresh blocks of $\lceil n/k\rceil$ days. Each player independently waits on a uniform $k$-set with probability $p$, or scans a uniform permutation of the cafés in disjoint batches of $k$. Pad the final short batch with distinct cafés already visited. Fresh labels and choices at every block make the renewal law valid even after conditioning on the past. Put $x=k^2d/n$ within a block. Two waiting caches survive with limiting probability one. Against one waiting cache, the fraction of the catalogue scanned is asymptotically $x/k$ and the $k$ waiting cafés form a uniform sample without replacement. Survival tends to $(1-x/k)^k$. Two scans contribute $k^2d$ distinct tests before the final partial batch, with row and column degrees at most $k$, giving survival $e^{-x}$ by the sparse permutation lemma. The final batch affects normalized cost by $o(1)$ and survival by $o(1)$. [Du, Lemma 2.1](https://arxiv.org/html/2612.11388v1#S2)

Integrating these three survival functions and dividing by the block success probability gives, in units of $n/k^2$,

$$
B_k(r)=\frac{kr^2+2[k/(k+1)]r+a}{2r+a},
\qquad r=\frac{p}{1-p}.
$$

Differentiating gives the minimizing positive root $`r_*`$ above and $`B_k(r_*)=k/(k+1)+kr_*`$. The strict improvement over one follows from $B_k(0)=1$ and $`B'_k(0)<0`$. At $`k=1`$ this particular construction recovers the Anderson–Weber coefficient. For every fixed $`k`$, temporal organization beats the mean $`1/h_{n,k}\sim n/k^2`$ of independent uniform daily caches.

### Optimality among synchronized waiting and full scans

The upper endpoint $`B_*=B_k(r_*)`$ is the exact limiting coefficient in units of $n/k^2$ within the following restricted class. Each block lasts $\lceil n/k\rceil$ days. A player either holds one $k$-set throughout, or scans a permutation in batches of $k$, padding its final batch as above. The block types, cache choices and scan orders may depend arbitrarily on private history. Both players still draw from one common law. This extends the complete-block theorem to every fixed capacity. [Du, Theorem 6.1](https://arxiv.org/html/2612.11388v1#S6)

Fix an integer $J$ of blocks and classify the labels on that horizon. The frequent labels are exactly the members of some waiting cache for all large $n$. There are at most $Jk$ on each side, and any tour visits each at most twice. Consider only the path up to the first block with different types. Previous simultaneous waits contribute only frequent–frequent tests. In previous simultaneous scans only $O_{J,k}(1)$ tests involve a frequent label, and each full block generates at most $kn+O_k(1)$ distinct rare–rare pairs. If $j$ previous blocks were joint tours, these facts and the distinct-test formula give the following lower bounds on survival at position $x\in[0,k]$ in the present block, uniformly up to $o(1)$.

| Current pair | Survival lower bound |
| --- | --- |
| Both wait | $e^{-kj}$ |
| Both scan | $e^{-kj-x}$ |
| One waits | $e^{-kj}(1-x/k)^k$ |

For the mixed case the $k$ waiting labels each acquire mixed coverage fraction at most $x/k+o(1)$. All other mixed coverage from the equal-type past or the scan's occasional visits to frequent labels contributes a total $o(1)$ to the fractions. This explains why the third row holds even when the scan order and waiting set depend on earlier blocks.

Use these three functions as an auxiliary survival profile and set it to zero after the first mixed block. Conditional on both private type strings having the same specified prefix, the next types are independent with a common waiting probability $p$. The auxiliary weight at their block entrance depends only on that prefix. Per unit of entrance weight the mean integral is $I=kp^2+2p(1-p)k/(k+1)+(1-p)^2a$ and the mean terminal weight is $D=p^2+(1-p)^2e^{-k}$. The minimization above gives $`I\ge B_*(1-D)`$, including at $`p=1`$. Sum this inequality over prefixes. If $`V`$ is the total expected integral through $`J`$ blocks and $`S`$ the final auxiliary weight, then $`V\ge B_*(1-S)`$. Also $V\ge JkS$ by monotonicity. Hence $V\ge JkB_* /(Jk+B_*)$. First send $n$ to infinity and then $`J`$ to infinity. The independent block law attains the matching upper bound.

Among strategies generated by stationary reversible private chains, the optimal finite-size mean with free replacement is exactly $1/h_{n,k}$. Prescribing the distribution of daily turnover gives an exact optimum at every deadline. [Reversible cache theorem](reversible-cache.md)

## Growing capacity

**Theorem 2.** For every integer sequence $1\le k=k(n)\le n$ with $k\to\infty$,

$$
h_{n,k}M_{n,k}\longrightarrow1 .
$$

Thus independent uniform daily caches achieve the unrestricted optimum to relative error $o(1)$. In particular, if $k=o(\sqrt n)$, then $M_{n,k}\sim n/k^2$. If $k^2/n\to\lambda\in(0,\infty)$, the limiting mean is $1/(1-e^{-\lambda})$. If $k^2/n\to\infty$, it is one day.

**Proof.** The independent scheme gives $M_{n,k}\le1/h_{n,k}$. For any two fixed private words through $d$ days, let $Z$ be the union of their $d$ Cartesian products. It has $|Z|\le dk^2$ and maximum row or column degree at most $dk$. Survival means that the uniform permutation misses $Z$. [Du, sparse forbidden-pair lemma](https://arxiv.org/html/2612.11388v1#S2)

If $\rho_n=k^2/n\to0$, fix $A>0$. For $d\le A/\rho_n$, the edge count is at most $An$ and the maximum degree is at most $An/k=o(n)$. The sparse lemma gives survival at least $e^{-d\rho_n}-o(1)$ uniformly over these days and schedules. Sum through $\lfloor A/\rho_n\rfloor$, multiply by $\rho_n$, and take the lower limit to obtain at least $1-e^{-A}$. Let $A$ increase. Here $h_{n,k}\sim\rho_n$, by the product formula for disjoint sets.

If $\rho_n\to\lambda\in(0,\infty)$, take any fixed integer $d$. The same edge bound is $O(n)$ and the maximum degree $dk=o(n)$. Survival is at least $e^{-d\lambda}-o(1)$. Summing first over any finite number of days and then sending the cutoff to infinity gives a lower bound $1/(1-e^{-\lambda})$. The product formula gives $h_{n,k}\to1-e^{-\lambda}$. In both bounded-$`\rho_n`$ cases, this formula follows by taking logarithms of $\prod_{i=0}^{k-1}(1-k/(n-i))$, whose logarithm is $-\rho_n(1+O(k/n))$.

If $\rho_n\to\infty$, disjointness probability is at most $e^{-\rho_n}$, and every strategy takes at least one day. Finally every subsequence admits a further subsequence along which $\rho_n$ converges in $[0,\infty]$, so the three cases imply the stated result. The proof uses the uniform permutation of the catalogue and free replacement of cache members.

Restricting the daily number of replacements changes the optimum. With $1\ll k\ll\sqrt n$ and at most $r$ replacements, it is asymptotic to $n/(2kr-r^2)$. [Proof for a daily replacement budget](cache-replacement.md)

## Quantitative gap for independent references

The one-slot majorization theorem shows that concentrating the private popularity vector weakly increases every failure probability and the mean meeting time. In particular, uniform popularity minimizes them. The penalty relative to uniform can be measured explicitly. [Private-popularity majorization theorem](caching.md#independent-requests-and-private-popularity)

In the one-slot model with $n\ge2$, suppose each player chooses independently across days from the same private distribution $p$ with positive coordinates. Let $u=(1/n,\ldots,1/n)$, $v=p-u$, and vary the distribution along $p_s=u+sv$ for $0\le s\le1$. Conditional on the fixed relative permutation $\pi$, the meeting time is geometric with parameter

$$
Q_\pi(s)=1/n+s^2 Z_\pi,\qquad Z_\pi=\sum_i v_i v_{\pi(i)}.
$$

Averaging over permutations gives $\mathbb E Z_\pi=0$ and $`\mathbb E Z_\pi^2=\|v\|_2^4/(n-1)`$, by expanding the square and sampling two distinct coordinates without replacement. Thus the excess probability of missing through day two under $`p_s`$ is exactly $`s^4\|v\|_2^4/(n-1)`$, obtained by expanding $`\mathbb E(1-Q_\pi(s))^2`$. For the mean, the reciprocal identity $`1/(a+z)=1/a-z/a^2+z^2/[a^2(a+z)]`$, applied at $`a=1/n`$, and $`Q_\pi(1)\le\|p\|_2^2`$ yield

```math
\mathbb E\tau-n
= n^2\mathbb E\!\left[\frac{Z_\pi^2}{Q_\pi(1)}\right]
\ \ge\ \frac{n^2\|p-u\|_2^4}{(n-1)\|p\|_2^2}.
```

Along a fixed ray the mean penalty is $`n^3s^4\|v\|_2^4/(n-1)+O(s^6)`$ as $s\downarrow0$, by the same reciprocal identity. The mean one-day success probability stays at $1/n$. On later days the histories still awaiting a meeting give more weight to relative labelings with a small collision probability.
