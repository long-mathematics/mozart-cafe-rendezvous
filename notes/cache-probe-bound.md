# Remembering failed probes gives stronger rendezvous lower bounds

For ordinary cafés the five-site mean satisfies $M_5\ge4.0028706664$, and the six-site mean satisfies $M_6\ge4.598526014655\ldots$. In the game with two unnamed banks of three cafés, the mean is at least $4.2707234845$. The clock counts the first visit as day one. The bounds hold for any pair of independent players using the same private strategy.

| Game | Prefix length | Earlier certified bound | Exact-probe certified bound |
| --- | ---: | ---: | ---: |
| Five ordinary cafés | 5 | $3.8634524257$ | $58065103699/15000000000=3.871006913266\ldots$ |
| Six ordinary cafés | 5 | $4.413321600366\ldots$ | $398607381367/90000000000=4.428970904077\ldots$ |
| Two banks of three | 5 | $4.241820240433\ldots$ | $8541446969/2000000000=4.2707234845$ |
| Five ordinary cafés | 6 | | $5003588333/1250000000=4.0028706664$ |
| Six ordinary cafés | 6 | | $413867341319/90000000000=4.598526014655\ldots$ |

The first three rows hold prefix length fixed. The last two rows also use one extra visit before the relaxation. The earlier bounds come from the [ordinary certificates](ordinary-attempts.md) and the [river certificates](river-attempts.md#lower-certificates-for-unrestricted-river-policies). The optimum of each original game remains open.

Donglei Du gives this exact coordinated recursion for ordinary four cafés in §9.1 of his preprint. Here we apply it to five and six ordinary cafés and to partitioned games, and compare it with a largest-single-probe lower bound at identical prefix lengths. [Du, §9.1](https://arxiv.org/html/2612.11388v1#S9.SS1)

## The optimal coordinated continuation

Let $G$ be the group of possible relative private labelings. An ordered pair of visits $(x,y)$ tests the set $`A_{xy}=\{\pi\in G:\pi(y)=x\}`$. After both private visit prefixes are fixed, the failed probes leave the set $S=G\setminus\bigcup A_{xy}$ of surviving labelings. Conditional on those failures the labeling is uniform on $S$. Imagine that a coordinator sees both histories and can prescribe every future pair of visits, with the true labeling still hidden. The coordinator can implement every continuation of the original players after their private random choices are fixed.

Write $F(S)$ for the minimum **sum**, over $\pi\in S$, of the additional visits to a meeting. The conditional mean is $F(S)/|S|$ when $S$ is nonempty. Each probe costs one visit for every surviving labeling. Only failures need another probe, so

```math
F(\varnothing)=0,\qquad
F(S)=|S|+\min_{x,y:\,S\cap A_{xy}\ne\varnothing}F(S\setminus A_{xy}).
```

This is the minimum-sum set-cover problem on the surviving labelings. Each survivor's cover time is the position of the first successful probe in the ordered list. Remembering the exact set $S$ permits different failed histories to reuse the same continuation calculation. The earlier lower estimate retained only $k=|S|$ and the largest possible single hit $b=\max|S\cap A_{xy}|$. Its value $`L(S)=k+(k-b)_++(k-2b)_++\cdots`$ remains a valid lower bound inside the recursion. The checker visits a largest-hit child first and skips alternatives whose lower bound is already at least the attained cost. [Feige, Lovász and Tetali on minimum-sum set cover](https://tetali.math.gatech.edu/PUBLIS/mssc_final.pdf) · [Exact checker](../certificates/verify_cache_probes.py)

On five ordinary cafés the prefix pair $(00012,00000)$ and the pair $(00120,00112)$ both leave 48 labelings and have a best single probe hitting 24. The first has optimal summed continuation cost 72. The second has cost 84. Knowing only the old pair of statistics gives 72 for both. The five-visit continuation improves for 1,150 of 2,704 ordered ordinary prefix pairs with five cafés, for 1,770 of 2,704 with six cafés, and for 12,105 of 44,521 with the six-café river partition.

## From the probe calculation to the unrestricted mean

For each prefix-orbit pair $i,j$, let $C_{ij}$ be the sum of the survival counts before each of the retained visits, plus $F(S)$ at the end. Given any independently sampled common prefix law $p$, the true expected meeting day is at least $p^\mathsf TCp/|G|$. For each game and horizon the checker reads an integer matrix $B$ and verifies the entrywise inequality

$$
C/|G|-BB^\mathsf T/10^{10}\ \ge\ \lambda\mathbf1\mathbf1^\mathsf T.
$$

Its quadratic form gives the claimed lower bound since $`\|B^\mathsf Tp\|^2\ge0`$ and $\sum_i p_i=1$. The factors were found by semidefinite optimization and rounding. The verifier recomputes every entry using Python integers, taking the minimum residual to recover $\lambda$ exactly. For the ordinary six-site game at five visits, keeping even the *old factor* and changing just the continuation raises the certified endpoint from $132399648011/30000000000$ to $26479930997/6000000000$. Refitting the factor gives the larger gain in the table.

Run `python3 -B certificates/verify_cache_probes.py` from the repository root. [Five cafés, five visits](../certificates/probe-five-h5.csv.gz) · [Six cafés, five visits](../certificates/probe-six-h5.csv.gz) · [Two banks of three, five visits](../certificates/probe-river-six-h5.csv.gz) · [Five cafés, six visits](../certificates/probe-five-h6.csv.gz) · [Six cafés, six visits](../certificates/probe-six-h6.csv.gz)

## Why the two-banks-of-two calculation gives equality

Split the eight labelings according to whether the players' private bank names agree. In each of the two resulting components the labeling is a pair of independent swap bits, one per bank. A failed probe rules out a value of one bit in one component. Each component therefore keeps a Cartesian product of bit subsets and has size 0, 1, 2, or 4.

A component of size two has a fixed bit and one probe testing that bit covers both remaining labelings. A component of size four splits into two disjoint probes, each covering two labelings. Thus a coordinator can first cover all such pairs and then any singletons. If both components are singletons, the best probe hits one. Otherwise, whenever a probe can hit two there is at most one singleton component. In every case the construction attains $L(S)$, at every horizon. The checker also enumerates all 100 reachable posterior sets and verifies $F(S)=L(S)$ for each. Any stronger two-banks-of-two bound using the same prefix length must exploit a different restriction, such as what each player can know about the other player's private history.
