# Finite renewal blocks and the four-café optimum

Weber asks about optimality with bounded memory in symmetric rendezvous, and Du compares finite-block constructions with the unrestricted four-café value. An explicit finite version is whether one independently repeated block of some fixed length $h$, with a fresh labeling at every renewal, attains $M_4$. This is a specialization of the memory question. Finite-state controllers can also carry state across block boundaries. [Weber, concluding discussion](https://doi.org/10.1287/moor.1110.0528) · [Du, §§12–14](https://arxiv.org/html/2612.11388v1#S12)

Let $\tau$ be the ordinary meeting day, $M=M_n$, and take a mean-optimal unrestricted law. Existence follows from compactness of private path laws and lower semicontinuity. Put $s_j=\Pr(\tau>j)$ and $e_j=\sum_{i\ge j}s_i$. Upon failure on day $j$ both players can start the entire ordinary strategy again on day $j+1$ with independent uniform private labels. For any fixed physical past this has fresh mean $M$, so optimality gives $e_j\le M s_j$. Consequently $e_{j+1}\le(1-1/M)e_j$ and $s_h\le M(1-1/M)^h$. [Compactness argument](ordinary-attempts.md#c1-an-exact-optimizer-must-keep-generating-new-histories)

A feasible $h$-block strategy takes the first $h$ actions of the optimal law and repeats with fresh private randomness and labels. Set $A_h=\mathbb E\min(\tau,h)$. Its exact renewal cost is $A_h/(1-s_h)$. Writing $B_h$ for the best $h$-block mean and using $A_h\le M$, we obtain
```math
0\le B_h-M\le \frac{M s_h}{1-s_h}.
```
Here $s_h<1$ for every $h\ge1$ because the initial visit meets with probability $1/n$. Finite independent renewal blocks therefore approximate the optimal mean geometrically. The bound applies to feasible infinite-play policies, in addition to [the separate estimate for capped objectives](horizon.md).

Every $B_h$ is a real algebraic number. There are finitely many canonical $h$-visit words. The simplex constraints on their probabilities and the pairwise coefficients for expected block duration and failure are rational. The success probability is at least $1/n$ for every word law. Thus the ratio of the two rational quadratic forms is continuous, attains its minimum, and its set of values is semialgebraic over the rationals by real quantifier elimination. Its least element is algebraic. This gives a necessary condition on $M_4$ for fixed-block attainment. It leaves open whether any $B_h$ equals $M_4$.
