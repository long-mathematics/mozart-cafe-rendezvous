# Open questions and resolved cases

Status checked 9 December 2026. The first six entries use independent, identical player strategies, distinct private café labels, unrestricted memory, and expected meeting day as the objective. The deadline and graph variants have different winning conditions or move rules.

## The ordinary expected meeting day

| ID | Question and source | Status |
| --- | --- | --- |
| C1 | What is the exact four-café value $M_4$ and a strategy attaining it? [Alpern, Problem 5](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=4) | **Open.** Du proves the lower bound $3.520020047429838\ldots$ and gives a feasible law near 3.562128. A revised law here has mean below 3.562087. [Original bounds](https://arxiv.org/html/2612.11388v1#S1) · [Revised upper bound](notes/four-cafe.md) |
| C2 | Find an optimal symmetric strategy for each finite $n\ge5$. [Cembrano, Fischer and Klimm, conclusion](https://arxiv.org/abs/2604.02058) | **Open in general.** Their construction beats Anderson–Weber for every finite $n\ge4$. The exact values at two and three cafés, in the meeting-day convention, are $2$ and $8/3$. [Three-location theorem](https://doi.org/10.1287/moor.1110.0528) |
| C3 | Does adding one café always weakly increase the optimal expected meeting day, $M_n\le M_{n+1}$? [Du, §§7 and 14](https://arxiv.org/html/2612.11388v1#S7) | **Open.** If $N=kn$ with $n,k\ge2$, then $M_N-M_n\ge1/n-1/N>0$. For $N>n$, monotonicity holds for the truncated meeting-day objective at horizons $h\le n+1$. |
| C4 | Does $M_n/n$ have a limit as $n\to\infty$? [Du, §14](https://arxiv.org/html/2612.11388v1#S14) | **Open.** The published lower bound on the liminf is 0.811543515639636 and the upper bound on the limsup is 0.828459808205238. The inequalities leave room for different subsequential limits. |
| C5 | Determine the optimal large-$n$ coefficient, or the liminf and limsup if they differ. [Anderson and Weber](https://doi.org/10.2307/3214827) · [Du, §§1 and 14](https://arxiv.org/html/2612.11388v1#S14) | **Open.** The proposed Anderson–Weber coefficient, approximately 0.828885, has been beaten in the unrestricted game. Du proves its optimality within synchronized blocks made entirely of waiting or a complete tour, even with temporal correlations in that class. |
| C6 | For the four-café finite-history lower bounds, can one keep the semidefinite relaxation order fixed and still reach $M_4$ as the horizon grows? [Du, §§13–14](https://arxiv.org/html/2612.11388v1#S13) | **Open.** Increasing both horizon and relaxation order gives convergence. Our [geometric estimate](notes/horizon.md) controls truncation before relaxation. It leaves fixed-order convergence unresolved. |

## What a river tells the players

| ID | Question and source | Status |
| --- | --- | --- |
| R1 | With $n$ cafés on each of two unnamed banks, when does knowing the partition strictly improve the ordinary $2n$-café optimum? [Alpern, Problem 6](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=4) | **Partial.** For $n=1$ the partition gives no extra structure. For $n=2$ the improvement is strict by the [12-day certificate](notes/four-cafe.md#two-cafés-on-each-bank). The exact optimum at $n=2$ and the general comparison remain open in the sources examined. |
| R2 | With $m$ unnamed sets of $r$ cafés each, how does the optimum depend on $(m,r)$? [Alpern, Problem 6 and its generalization](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=4) | **Open in general.** The players can always ignore the partition. A partition into equally sized sets supplies structure without providing an identifiable set on which to coordinate. The case $(2,2)$ is R1. |

## Meeting by a deadline

Here $T$ is a specified deadline and success means meeting at least once by $T$. The questions below are from Dani, Hayes, Moore and Russell. Their complete-graph theorem puts the threshold for success probability tending to one at $4n$. For fixed $\alpha<4$, every symmetric strategy has a failure probability bounded away from zero by time $\alpha n$. [Paper and theorem](https://arxiv.org/abs/1609.01582)

| ID | Question and source | Status |
| --- | --- | --- |
| D1 | For $T=\alpha n$ with $1<\alpha<4$, what is the optimal meeting probability and which strategies achieve it? [§5, first question](https://arxiv.org/pdf/1609.01582#page=19) | **Open in general.** The early regime through $n$ has an asymptotically optimal Anderson–Weber-type strategy. The $4n$ threshold alone does not give the success curve in between. |
| D2 | How fast can the optimal failure probability decay when $T>4n$? [§5, second question](https://arxiv.org/pdf/1609.01582#page=19) | **Open in general.** Repeating the published construction attains inverse-polynomial failure in $O(n\log n/\log\log n)$ steps. |
| D3 | Can a rendezvous code of length $O(n)$ have at least $n^c$ schedules for some constant $c>0$? [Definition 6, §3.3 and §5](https://arxiv.org/pdf/1609.01582#page=7) | **Open construction question.** In such a code, for each ordered pair of distinct schedules there are $n$ common time indices where one schedule covers all labels and the other waits at a single label. A polynomial-size code would give inverse-polynomial failure with a linear deadline. |
| D4 | On the $d$-dimensional hypercube with $n=2^d$ vertices, must every classical symmetric strategy fail with probability bounded away from zero by time $(4-\varepsilon)n$, for every fixed $0<\varepsilon<4$? [§4 for moves and §5 for the conjecture](https://arxiv.org/pdf/1609.01582#page=19) | **Conjectured.** Players have private graph labelings, can wait or traverse an edge, and meet at a vertex. The complete-graph lower bound is known. The smaller set of hypercube relabelings gives the players information that the complete-graph proof cannot assume. |

## Historical status

The classical Anderson–Weber optimality proposal has separate finite and asymptotic answers. The strategy is optimal at two and three locations. Weber exhibited an improvement at four. Cembrano, Fischer and Klimm gave improving strategies for every finite $n\ge4$. Du disproved unrestricted asymptotic optimality in a December 2026 preprint. The $4n$ high-probability deadline threshold is a theorem for a different objective. [Original proposal](https://doi.org/10.2307/3214827) · [Weber's four-location example](https://arxiv.org/abs/0912.0670) · [Finite-$n$ result](https://arxiv.org/abs/2604.02058) · [Asymptotic result](https://arxiv.org/abs/2612.11388) · [Deadline theorem](https://arxiv.org/abs/1609.01582)
