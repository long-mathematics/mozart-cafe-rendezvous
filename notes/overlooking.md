# Three cafés when a meeting can be overlooked

Start at two distinct, uniformly matched homes. A visit to the same café is recognized with probability $q$, independently on every occasion, where $0<q\le1$. Let $R(q)$ count subsequent visits to the first recognized meeting. Weber conjectures that the Anderson–Weber strategy is optimal on three cafés with overlooking. It stays at home for two visits with probability $1/3$ and otherwise tours the two other cafés in random order. Its mean is $3/q-1/2$. [Weber, §4](https://www.statslab.cam.ac.uk/~rrw1/research/K3%20revised.pdf#page=11) · [Published article](https://doi.org/10.1287/moor.1110.0528)

## Two-visit blocks

**Proposition.** Among all symmetric strategies that independently redraw a two-visit schedule and a private labeling of the non-home cafés at every block, the optimum is exactly $3/q-1/2$.

Pre-sample schedules along the history of no detection. Write $p_i$ for the probability of visiting home in position $i$ of a block. Each other café has marginal probability $(1-p_i)/2$. Given distinct homes, the one-visit co-location probability is
```math
m_i=p_i(1-p_i)+(1-p_i)^2/4=1/3-3(p_i-1/3)^2/4.
```
Let $b$ be the probability of physical co-location at both visits. The expected number of visits spent in the block is $A=2-qm_1$ and the probability of detecting at least one meeting is $D=q(m_1+m_2)-q^2b$. For every fixed pair of distinct physical homes these probabilities are the same. Independent redrawing makes the mean $A/D$ when $D>0$. Direct expansion gives
```math
A-(3/q-1/2)D=(3+q/2)(1/3-m_1)+(3-q/2)(1/3-m_2)+(3q-q^2/2)b\ \ge0.
```
The specified Anderson–Weber law has $m_1=m_2=1/3$ and $b=0$. Two simultaneous tours share just one non-home café where a meeting is possible, and a tour passes a waiting home only once. Thus it attains equality. The same lower bound applies if the independently redrawn block laws vary with calendar time: multiply each block inequality by its entry probability and sum, using eventual success for a finite mean.

## Unrestricted strategies

**Proposition.** For unrestricted symmetric strategies,
```math
\max\{5/(2q),\ 3/q-1\}\le R(q)\le3/q-1/2.
```
Consequently $\lim_{q\downarrow0}qR(q)=3$. Across the whole parameter range the remaining additive gap is at most half a visit.

In an arbitrary pre-sampled schedule the same marginal calculation gives at most $1/3$ probability of co-location at each visit. If $C_t$ counts co-locations through visit $t$, then $\mathbb E C_t\le t/3$. Survival has probability $\mathbb E(1-q)^{C_t}$. Interpolate the values $(1-q)^j$ linearly between successive nonnegative integers (including value one at zero). This gives a convex decreasing function. Jensen's inequality at $t=3j+r$, $0\le r<3$, bounds survival below by $(1-q)^j(1-rq/3)$. Summing over $t\ge0$ yields $3/q-1$.

For the other bound, independently mark each calendar day visible with probability $q$. Detection occurs exactly on the first visible co-location. Conditional on the entire visibility calendar, the subsequences of private actions on the visible dates have independent identical laws and can be implemented in the distinct-home perfect-detection game. Weber's theorem gives at least $5/2$ expected visible visits up to detection. The expected number of visible visits up to detection equals $q$ times the expected total visits: the event of needing day $t$ is independent of its visibility. Summation proves the bound, with the infinite-mean case immediate. At $q=1$ it recovers the exact value. Arbitrary correlations across more than two visits remain the obstruction to the full conjecture.

## Anderson–Weber's conjecture on missed meetings at larger sizes

In §5(5) Anderson and Weber ask whether, for each size, one common optimal policy can serve every positive detection probability. Weber singles out the three-location case. The large-size question ranges over all symmetric policies. [Anderson and Weber, §5](https://www.statslab.cam.ac.uk/~rrw1/publications/Anderson%20-%20Weber%201990%20The%20rendezvous%20problem%20on%20discrete%20locations.pdf#page=13)

For $n\ge2$ and distinct initial homes, the one-day co-location probability is
```math
2p(1-p)/(n-1)+(n-2)(1-p)^2/(n-1)^2
=1/n-\frac{n}{(n-1)^2}(p-1/n)^2 .
```
The same interpolation proof at $t=nj+r$ and uniform random visits give
```math
n/q-(n-1)/2 \ \le R_n(q)\le n/q .
```
Hence every fixed size has the same leading coefficient $n$ in the rare-detection limit. In the restricted Anderson–Weber family with constant waiting probability $p$, every block has $n-1$ visits and expected co-locations $(n-1)m$, where $m$ is the displayed one-day probability. As $q\downarrow0$ the block succeeds with probability $q(n-1)m+O_n(q^2)$, and its expected time tends to $n-1$. Thus its leading coefficient is $1/m$ for $m>0$, minimized uniquely at $p=1/n$. This criterion tests a proposed universal policy, but it does not identify the optimum over all history-dependent laws.
