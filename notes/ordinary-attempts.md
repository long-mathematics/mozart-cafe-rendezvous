# Finite symmetric rendezvous and the four-café relaxation

The ordinary meeting day starts at 1. $M_n=1+(1-1/n)R_n$, where $R_n$ counts additional visits conditional on distinct initial cafés. The unrestricted values $M_4$ and $M_5$ remain open.

## C1. An exact optimizer must keep generating new histories

Call the day-one café 0. Name the other cafés in order of first use. A canonical prefix records these names for the next $h$ visits. An infinite private law on these words attains $R_n$. Indeed, infinite canonical words form a closed subset of a compact product of finite alphabets. Probability laws on that space form a compact set. Every finite truncation is continuous in the law, as it depends polynomially on finitely many prefix probabilities. Their supremum, the expected cost, is lower semicontinuous. Independent uniform visits give finite cost.

**Proposition.** Let $p_h(u)$ be the prefix probabilities for any law attaining $R_n$. Write $D_n$ for the number of derangements of $n$ letters and $\eta_n=D_n/(n!-(n-1)!)$. For every $h\ge0$,

$$
\sum_u p_h(u)^2\ \le\ \frac{R_n}{\eta_n}(1-1/R_n)^h.
$$

**Proof.** Write $s_h=\Pr(T>h)$ for the probability of still being separated after $h$ additional visits and $e_h=\sum_{j\ge h}s_j$. Keep the original first $h$ visits and, upon failure, run a fresh optimal law from the two current cafés. Each player independently gives the other cafés new uniform labels. The conditional continuation cost is exactly $R_n$ for every fixed distinct pair of physical cafés. Optimality gives $e_h\le R_ns_h$, so $e_{h+1}=e_h-s_h\le(1-1/R_n)e_h$. Since $e_0=R_n$, the geometric bound follows. When two private prefixes agree, any relative labeling that is a derangement avoids every meeting in that prefix. Among the $n!-(n-1)!$ equally likely relative labelings with distinct homes there are $D_n$ derangements. Hence $\eta_n\sum_u p_h(u)^2\le s_h\le e_h$. ∎

For four cafés, $\eta_4=1/2$. The reciprocal of the sum of squares, and consequently the number of positive-probability prefixes, must grow at least exponentially. More generally, any *finite-mean* infinite law has no atom. An atom of mass $z>0$ gives probability at least $\eta_nz^2$ of never meeting. Finite tables renewed independently after each failed block generate infinite laws compatible with this restriction. [Four-café upper certificate](four-cafe.md)

## C2. Two finite refinements of first-same-or-different

Cembrano, Fischer and Klimm (CFK) propose lowering the time of their first-same-or-different (FSD) strategy by retuning the waiting probability and by applying the correlation every third **moving** round. Both proposals give strict improvements for every finite $n\ge4$ in the senses below. Du's separate four-café bound beats the entire calendar-round family, including its best waiting probability. [CFK, §5](https://arxiv.org/html/2604.02058v3#S5) · [Du, §12.1](https://arxiv.org/html/2612.11388v1#S12.SS1)

Each round has $l=n-1$ visits. A player independently waits at home with probability $p$ or tours all non-home cafés with probability $1-p$. In ordinary Anderson–Weber (AW) all tours are uniform and independent. CFK's calendar strategy groups the rounds in threes. For a player touring in all three rounds, the third tour starts at the first location of both preceding tours if those locations agree, and otherwise starts uniformly outside their pair. The rest of the tour is uniform. The moving-round version groups each player's tours, ignoring its waits, into threes with this same rule.

**Theorem.** At any AW-optimal waiting probability $`p_*`$, decreasing $`p_*`$ slightly strictly improves calendar FSD. For every $0<p<1$, moving-round FSD is strictly faster than calendar FSD at the *same* $p$. At $p=0$ the two FSD implementations coincide. These comparisons leave optimality among unrestricted strategies open.

**Proof.** Fix distinct homes. Set $a=p^2$, $b=(1-p)^2$. Write $d$ for the failure probability of one ordinary two-tour round and $k$ for the expected number of visits used in that round, capped at $l$. A mixed wait/tour round guarantees a meeting, with expected duration $n/2$. Thus AW's round survival probability and conditional expected time are

$$
q=a+bd,\qquad V=\frac{al+np(1-p)+bk}{1-q}.
$$

In a block of three rounds in which both always tour, let $K$ and $\delta$ be the AW cost minus FSD cost up to the end of the block, respectively its AW failure probability minus its FSD failure probability. The cost caps a failure at $3l$. These two numbers do not depend on $p$. Costs and survival coincide before the third round. A mixed third round has the same expected duration under both rules even when both earlier rounds were tours. To see this, fix both homes and the mover's first two entire tours. An independent opponent tour avoids a given tour with probability $d$ for *every* order of that given tour, by a simultaneous permutation of time slots. Conditioning on both failures therefore leaves the mover's own first two tours independent and uniform. Its resulting third tour is marginally uniform by symmetry of its non-home labels. The waiting player's home is hit in a uniformly distributed position. A double wait always consumes $l$ visits and fails. Any previous mixed round has already ended the game.

Put $G=K+\delta V$. Evaluate a three-round block with continuation charge $V$ after failure. Compared with AW, calendar FSD reduces this charged cost by exactly $b^3G$. Its failure probability is $q^3-b^3\delta$. After a failed block, new tours have the same future law for every fixed pair of distinct homes. The renewal identity consequently gives

$$
 V-R_{\rm cal}=\frac{b^3G}{1-q^3+b^3\delta}.
$$

CFK's Theorem 3 proves the left side positive for $n\ge4$ and $0\le p<1$, so $G>0$. Their Theorem 2 also gives $\delta\ge0$, with equality at four cafés. [CFK, §§4.1–4.2](https://arxiv.org/html/2604.02058v3#S4)

For moving-round FSD, skip double waits until the next round that is not a double wait. Given such a round, its probability of two tours is $B=b/(1-a)$. Every other outcome meets for certain. Thus surviving players count the same moving rounds, and a block of three of these effective rounds renews after failure. At each effective round the previously skipped waits contribute an independent geometric delay. Its distribution is the same for both strategies. In a block its expected delay is also the same as for AW because survival through either of its first two effective rounds is unchanged. The comparison with the same continuation charge $V$ now gives

$$
 V-R_{\rm mov}=\frac{B^3G}{1-(Bd)^3+B^3\delta}.
$$

After canceling $G>0$ and multiplying by the positive denominators, the moving-round gain is strictly larger exactly when $1-(a+bd)^3>(1-a)^3-(bd)^3$. The difference is $3a(1+bd)(1-a-bd)>0$.

For retuning, $V$ has an interior minimum. In odds $t=p/(1-p)$, $V=(lt^2+nt+k)/(2t+1-d)$. At zero its derivative has the sign of $n(1-d)-2k<0$. Indeed, at every visit of the pure-touring scheme, the chance of meeting there without requiring a first meeting is $(n-2)/(n-1)^2<1/n$, conditional on distinct homes. The union bound through the first $n-1$ visits gives $V(0)=k/(1-d)>n/2$. As $t\to\infty$, $V\to\infty$. At any minimizer $`p_*`$, both $`V'=0`$ and $`G'=\delta V'=0`$. The multiplier $`b^3/(1-q^3+b^3\delta)`$ is strictly decreasing. Its reciprocal equals $`(1-q^3)/(1-p)^6+\delta`$, with derivative $`6(1-pq^2)/(1-p)^7>0`$, using $`q+(1-p)q'/2=p`$. Consequently $`R'_{\rm cal}(p_*)>0`$, as required. ∎

At five cafés $k=97/32, d=11/24, K=271/18432, \delta=17/4608$. With $p=3/10$ the moving-round law gives

$$
M_5\le \frac{2291949091}{523815040}<4.375494.
$$

At this same $p$, calendar FSD gives $146605046179/33499078060\approx4.376390$ and AW gives $7204/1645\approx4.379331$. The checker enumerates tours conditional on their first locations to verify all four constants. [Exact checker](../certificates/verify_ordinary.py)

## C3. Strict consecutive comparisons through six cafés

The exact values $M_2=2, M_3=8/3$ and Du's four-café lower bound give the first two strict comparisons. The following additional bounds prove $M_4<M_5<M_6$.

| Size | Certified lower bound | Feasible upper bound used |
| --- | ---: | ---: |
| 4 | Du's $16896096227663227/4800000000000000$ | $8535853278513273/2397071472110660<3.560951$ |
| 5 | $38634524257/10^{10}=3.8634524257$ | $2291949091/523815040<4.375494$ |
| 6 | $132399648011/30000000000>4.41332$ | |

The four-café certificates and the five-café upper strategy are described above. The lower bounds at five and six use the following finite certificate. Take all $52$ canonical words of length five **including day one**. Given words $u,v$, start with the pool of all $n!$ relative permutations. On each day add the current pool size to a cost $A$, then delete all permutations for which the pair meets that day. At the end let $s$ be the size of the remaining pool, and let $z$ be the largest number of these permutations satisfying any one equation $\pi(j)=i$. Along a joint continuation with no meeting, any day can eliminate at most $z$ of the original survivors. Hence total cost summed over all permutations, including future visits, is at least

$$
H_{uv}=A+\sum_{j\ge0}(s-jz)_+.
$$

When $s=0$, the remaining sum is zero. This lower bound even permits the two players to know each other's full visit schedules before trying to meet. Alternatively, first fix both infinite private schedules and average over the uniform relative permutation. The bound then depends only on their two prefixes.

For each $n$, the supplied matrix $F$ has one integer row per canonical word. Direct integer comparison gives $H_{uv}/n! - (FF^{\mathsf T})_{uv}/10^{10}\ge c_n$ entrywise, where $c_n$ is the displayed lower bound. For any common private prefix distribution $x$, its unrestricted expected cost is at least $`x^{\mathsf T}Hx/n!\ge c_n+\|F^{\mathsf T}x\|_2^2/10^{10}\ge c_n`$. The checker computes the minimum of all entries of the residual, exploiting its symmetry. The Gram matrices were found numerically and rounded. Verification uses only integers and exact fractions. [Five-café integer factor](../certificates/five-cafe-lower-gram.csv) · [Six-café integer factor](../certificates/six-cafe-lower-gram.csv) · [Exact checker](../certificates/verify_ordinary.py) · [Four-café certificates](four-cafe.md)

Du proves strict monotonicity for divisibility pairs and short-horizon monotonicity across sizes. Consecutive-size monotonicity in general remains open. CFK attribute computational bounds through five cafés to Junjie Fan's 2009 thesis. Cambridge's public record supplies the bibliographic entry but restricts full-text access, so we do not attribute a numerical five-café bound to Fan. [Du, §7](https://arxiv.org/html/2612.11388v1#S7) · [CFK, §1](https://arxiv.org/html/2604.02058v3#S1) · [Fan, thesis record](https://www.repository.cam.ac.uk/handle/1810/252151)

## C6. Uniform geometric convergence at every fixed order

Use Du's notation $C_h$ and $\ell_m(C_h)$ for the conditional four-café truncated cost and its order-$`m`$ lower relaxation. Feasibility means the pair matrix $Y$ is positive semidefinite and is the pair marginal of an exchangeable $`m`$-tuple of histories. Such a tuple has a law invariant under permutations of its coordinates. Set $v_{m,h}=\ell_m(C_h)$, $v_{m,0}=1$, $v_m=\lim_h v_{m,h}$, and let $R_0>1$ be the cost of any feasible ordinary conditional strategy. The limits exist by Du's monotonicity and $v_{m,h}\le R_4\le R_0$. [Du, Theorems 13.1–13.2](https://arxiv.org/html/2612.11388v1#S13)

**Proposition.** For all $m\ge2, h\ge1$,

$$
0\le v_m-v_{m,h}\le(R_0-1)(v_{m,h}-v_{m,h-1})
\quad\text{and}\quad
0\le v_m-v_{m,h}\le(R_0-1)(1-1/R_0)^h.
$$

**Proof.** Fix a minimizing pair matrix at horizon $h$, which exists by finite-dimensional compactness. Let $b_h$ be its probability of surviving all $h$ visits, when the sampled word pair is played with an independent uniform relative labeling of distinct homes. Projecting the matrix to length $h-1$ is feasible and has cost $v_{m,h}-b_h$. Thus $b_h\le v_{m,h}-v_{m,h-1}$.

For any longer horizon, extend each coordinate of an exchangeable realizing tuple separately using the same stochastic kernel $P$. From the coordinate's last café start the strategy of cost $R_0$, assigning fresh uniform labels to the other cafés and recording the extension in the original canonical coordinates. The kernel depends only on the coordinate being extended. Independent draws preserve exchangeability. The extended pair matrix $P^{\mathsf T}YP$ is positive semidefinite. Conditional on every surviving prefix pair and every fixed relative labeling, the two final cafés are distinct and the fresh private draws give expected further time $R_0$. Therefore the longer relaxed optimum is at most $v_{m,h}-b_h+b_hR_0$, also valid after taking its horizon limit. This proves the first estimate. With $e_h=v_m-v_{m,h}$ it implies $e_h\le(1-1/R_0)e_{h-1}$. Since $e_0\le R_0-1$, iteration proves the second. ∎

**Distance between the infinite-horizon levels.** Put $r=1-1/R_0$. The same geometric restart bound for the exact simplex problems and Du's finite-order comparison imply, for every $h\ge1$,

$$
0\le R_4-v_m\le (R_0-1)r^h+\frac{h+1}{m-1}.
$$

Indeed $R_4-v_m\le R_4-L_h+L_h-v_{m,h}$. Taking $h=\max(1,\lceil\log(m-1)/(-\log r)\rceil)$ gives $R_4-v_m=O(\log m/m)$. This estimates the order loss and separately limits the error of computing any particular fixed-order limit by a finite horizon. Whether $v_m=R_4$ for some finite $m$ remains open. [Exact-horizon restart estimate](horizon.md)

## Anderson–Weber conjecture (2) on a three-café deadline

Anderson and Weber's §5(2) predicts that their three-café strategy maximizes the probability of meeting within $k$ steps for **every** $k$. It is false already at day six with fully private labels. Weber proves that AW minimizes the sum of the survival probabilities through each deadline, equivalently $\mathbb E\min(T,k+1)$, which is a different assertion. [Anderson and Weber, p. 851, §5(2)](https://www.statslab.cam.ac.uk/~rrw1/publications/Anderson%20-%20Weber%201990%20The%20rendezvous%20problem%20on%20discrete%20locations.pdf#page=13) · [Weber, Theorem 2.1 and preceding discussion](https://www.statslab.cam.ac.uk/~rrw1/research/K3%20revised.pdf#page=2)

**Six-day counterexample.** Each player chooses the following private word with probability equal to its weight divided by 36. The day-one home is the first 0. Given a first-day miss, the four relative permutations with $\pi(0)\ne0$ are equally likely.

| Weight | Six-day words |
| ---: | --- |
| 2 each | 001000, 010000, 011111 |
| 5 each | 001121, 001210, 010102, 010211, 011002, 011120 |

The weighted failure count is 360 of $4\cdot36^2=5184$, giving $5/72$ conditional on distinct homes. For AW, each two-visit block fails with probability $1/3$ and its first visit fails with probability $2/3$. By the fifth additional visit it therefore fails with probability $(1/3)^2(2/3)=2/27$. Multiplying by the initial miss probability $2/3$, the displayed law fails by day six with probability $5/108<4/81$, the AW probability. [Integer replay](../certificates/verify_three_deadlines.py)

**The role of clockwise information at day five.** Weber reports a four-additional-visit conditional failure probability $1/10$ against the AW probability $1/9$. In the common-clockwise model, a direct construction chooses uniformly among 0000, 1021, 2100, 2221, 1012, 2212, 0120, 2011, 0102, 1222. Digits are clockwise offsets from the player's home. For every two different schedules the coordinate differences include both nonzero residues modulo three, guaranteeing a meeting for either relative home displacement. Two equal schedules always fail, giving $1/10$. [Weber, §2](https://www.statslab.cam.ac.uk/~rrw1/research/K3%20revised.pdf#page=2) · [Integer replay](../certificates/verify_three_deadlines.py)

With fully private labels, every law has conditional failure probability at least $422121/4000000>1/10$ at that deadline. Index its canonical private prefixes by all 41 five-letter words beginning with home 0. Let $J_{uv}$ count the relative permutations with distinct homes that avoid meeting on all visits. The integer matrix $F$ supplied here satisfies

$$
10^6J_{uv}-(FF^{\mathsf T})_{uv}\ge422121
$$

for all word pairs. Averaging against any independent common word law $x$ leaves a nonnegative squared norm $`\|F^{\mathsf T}x\|_2^2`$ and proves the bound after division by $4\cdot10^6$. The proof gives a strict information benefit at this particular deadline and leaves the exact private-label day-five optimum unresolved. [Integer factor](../certificates/three-cafe-deadline-gram.csv) · [Integer replay](../certificates/verify_three_deadlines.py)
