# Mozart Café rendezvous

Four indistinguishable cafés, two friends and no shared names. Both follow the same strategy with independent private randomness. How soon can they meet on average? **The exact four-café value is open.** Counting the first visit as day one, the best bounds documented here are $3.520020047429838<M_4<3.560950675784$. If the friends can tell which cafés share a riverbank, a strategy on two banks of two beats the ordinary lower bound. [Alpern's original questions 5–6][alpern] · [Du's lower bound][du] · [Four-café certificates](notes/four-cafe.md)

**Beyond the Mozart Café: The asymptotic value of symmetric rendezvous on complete graphs** proves that $M_n/n$ converges, answering an open question of Du. The same argument proves that the optimal probability of meeting by day $\lfloor\alpha n\rfloor$ has a limit for each fixed $\alpha\ge0$. Christopher D. Long submitted the manuscript to Hexagon on 9 December 2026. It was under moderation as of that date. [Manuscript source](papers/beyond-the-mozart-cafe/main.tex) · [Proof](notes/asymptotic-limit.md) · [Du’s open question](https://arxiv.org/html/2612.11388v1#S14)

This repository tracks questions about private labels, expected time, deadlines, and information such as riverbanks or marked homes. Our AI-assisted proofs and counterexamples are research drafts awaiting independent mathematical review. Status checked **9 December 2026**. The [source register](PROBLEMS.md) identifies the authors' conjectures and the finite variants formulated here.

## What the caching interpretation gives

For two fixed schedules, each failed day rules out a proposed pairing of private café labels. Recording the tested pairs gives an exact survival calculation. The arrangement matters: at four cafés two distinct probes sharing a row find a match with probability $1/2$, while two probes in different rows and columns succeed with probability $5/12$. This lets us reuse information from previous failures when certifying lower bounds. Du already uses the exact coordinated continuation on four cafés. Applying it at other sizes gives $M_5\ge4.0028706664$ and $M_6\ge4.59852601465$. [Pair-cache calculation and connections to our caching research](notes/caching.md) · [Exact continuation bound](notes/cache-probe-bound.md)

There is also a sharp limit on a family of cache-based strategies. If each café choice is the output of an independent stationary **reversible Markov chain** on a private state, the expected meeting day is at least $n$. Independent uniform visits attain it. At four cafés that whole class takes at least four days on average. The best known ordinary strategies use tour positions and visit history in ways outside that class. [Reversible-chain theorem, assumptions and examples](notes/caching.md)

With a cache of $k$ cafés per player, the meeting day is the first day their caches overlap. The normalized optimum has a limit at each fixed $k$. When $k$ grows, fresh uniform caches are asymptotically optimal if full replacement is allowed. With $1\ll k\ll\sqrt n$ and at most $r$ replacements per day, the optimum is asymptotic to $n/(2kr-r^2)$. A sliding first-in, first-out window with occasional independent restarts attains it. [Cache overlap theorems](notes/cache-rendezvous.md) · [Replacement-budget proof](notes/cache-replacement.md) · [Exact finite-size optimum for stationary reversible caches](notes/reversible-cache.md)

## Questions previously resolved by others

| Question | Established result |
| --- | --- |
| Is the Anderson–Weber wait-or-tour policy optimal for the mean? | Yes at two and three cafés: $M_2=2$ and $M_3=8/3$. Weber beat it at four. Cembrano, Fischer and Klimm beat it at every finite $n\ge4$. [Anderson–Weber][aw] · [Weber on three cafés][weber] · [Weber on four](https://arxiv.org/abs/0912.0670) · [CFK][cfk] |
| Does Anderson–Weber attain the best asymptotic coefficient? | Du's preprint disproves unrestricted asymptotic optimality, and proves the Anderson–Weber coefficient optimal among synchronized blocks consisting entirely of waiting or a complete tour. [Du, §§3 and 6][du] |
| How long does nearly certain rendezvous take on the complete graph? | Dani, Hayes, Moore and Russell prove the threshold is $4n$. For each fixed $\alpha<4$ failure by $\alpha n$ is bounded away from zero. The optimal curve on each side of the threshold is a finer question. [Complete-graph deadline theorem][dhmr] |

## Questions answered in our research drafts

| ID | Question | Answer and evidence |
| --- | --- | --- |
| C4 | Does the unrestricted normalized mean $M_n/n$ converge? | **Yes.** A private schedule on a finite catalogue can be dilated to every sufficiently large catalogue while preserving the distinct tests that govern survival. The same construction gives a limiting success probability at every linear deadline. [Du’s question][du] · [Limit proof](notes/asymptotic-limit.md) · [One-sided finite-size estimate](notes/finite-size-rate.md) |
| F1 | Can the waiting probability in CFK's first-same-or-different strategy be improved? | Yes for every $n\ge4$. Decreasing the Anderson–Weber optimizer slightly shortens the mean. [Original proposal][cfk5] · [Proof](notes/ordinary-attempts.md#c2-two-finite-refinements-of-first-same-or-different) |
| F2 | Does applying CFK's correlation every third **moving** round improve on every third calendar round? | Yes for every $n\ge4$ and the same waiting probability $0<p<1$. [Original proposal][cfk5] · [Renewal proof and five-café example](notes/ordinary-attempts.md#c2-two-finite-refinements-of-first-same-or-different) |
| D4 | Does the complete graph's $4n$ high-probability lower threshold also hold on the hypercube? | **No.** A symmetric strategy using only waits and single-edge moves meets with probability $1-o(1)$ by $2n$ visits, $n=2^d$. Its private tours use the fact that both homes have the same Hamming distance in either coordinate frame. The factor 2 is sharp for meetings at a home. The unrestricted optimal constant lies between 1 and 2. [Original conjecture][dhmr] · [Construction and proof](notes/deadline-attempts.md#d4-a-hypercube-strategy-meeting-by-twice-the-number-of-vertices) |
| D5 | Does Anderson–Weber maximize meeting probability at **every** three-café deadline? | **No.** Nine private schedules give day-six failure $5/108$, below Anderson–Weber's $4/81$. Weber's shared-clockwise example and our bound without clockwise information also distinguish the two games at day five. [Anderson–Weber, §5(2)][aw] · [Words and exact counts](notes/ordinary-attempts.md#andersonweber-conjecture-2-on-a-three-café-deadline) |
| R5 | At what deadline does the $3+3$ river partition first give an advantage? | **Day three.** The exact optimum rises from $131/306$ to $13/30$. At $2+2$ the day-three optimum equals the ordinary $41/68$. [Model source][alpern] · [Three-visit proof](notes/river-attempts.md#three-visits-at-four-and-six-cafés) |
| M1 | Is the mixed symmetric three-café marked-start value $7/6$ when the clock starts at zero? | **Yes.** Given distinct initial homes the optimum is $7/4$. A two-visit lower certificate covers all private mixtures and all revisits. The original authors supplied the attaining pure strategy. [Baston–Gal, §3][bg] · [Proof](notes/markstart-three.md) |
| M2 | With marked homes and different player roles, when does one waiting while the other tours first cease to be optimal? | **At five cafés.** At four the optimum is $3/2$ from time zero. At five a one-excursion strategy gives $19/10$ instead of $2$ and improves on wait-and-tour for every larger size. [Baston–Gal, §3][bg] · [Lower bound and strategy](notes/markstart-asymmetric.md) |
| K1 | Can stationary reversible private memory improve on uniform visits? | **No in this class.** At any fixed one-step repeat probability, an explicit stay-or-switch rule attains the optimal success probability at every deadline. Uniform independent visits minimize the class's mean at $n$. [Caching question and theorem](notes/caching.md) |

## Partial resolutions and their limits

Write $R_n$ for additional visits conditional on distinct first cafés. Then $M_n=1+(1-1/n)R_n$. The marked-start papers in the preceding table give **unconditional time from zero**, which is one less than our meeting-day convention.

| ID | Open question | What an attempt establishes |
| --- | --- | --- |
| C1 | What is $M_4$ and which law attains it? | An optimal infinite law exists and must generate exponentially many different positive-probability histories. The certified endpoints still differ by about 0.04093 day. [Source][alpern] · [History bound](notes/ordinary-attempts.md#c1-an-exact-optimizer-must-keep-generating-new-histories) · [Numerical interval](notes/four-cafe.md) |
| C2 | What are the exact optima for each $n\ge5$? | At five, $4.0028706664\le M_5<4.375494$. The lower bound uses a cache of failed probes, the upper a moving-round tour law. Neither construction identifies the optimizer. [CFK][cfk] · [Upper strategy](notes/ordinary-attempts.md) · [Lower certificate](notes/cache-probe-bound.md) |
| C3 | Does $M_n\le M_{n+1}$ for all $n$? | The inequalities are strict through six cafés. Du proves strict increase when the smaller size divides the larger and monotonicity for short truncations. General consecutive sizes remain open. [Anderson–Weber, §5(1)][aw] · [Du, §7][du] · [Finite certificates](notes/ordinary-attempts.md#c3-strict-consecutive-comparisons-through-six-cafés) |
| C5 | What is the limiting coefficient? | Du’s lower bound and a 220-component strategy give $0.811543515639636275397644040430\le c\le0.828454765683553383617358951248$. The strategy orders a tour by the probability that each group contains the waiting opponent, then improves its prefixes and mixture weights. [Prior bounds][du] · [Ordering rule and certificate](notes/asymptotic-strategy.md) |
| C6 | Does a fixed semidefinite relaxation order reach the true four-café value as the horizon grows? | Every fixed order converges geometrically to its own limit. The distance of that limit from the true conditional value is $O(\log m/m)$ at order $m$. Equality at finite $m$ remains open. [Du, §§13–14][du] · [Proof](notes/ordinary-attempts.md#c6-uniform-geometric-convergence-at-every-fixed-order) |
| C7 | Does some finite independently repeated block attain the exact four-café value? | The best block means approach the unrestricted optimum geometrically, and each fixed-length optimum is algebraic. Finite attainment remains open. [Motivation][weber] · [Proof](notes/finite-blocks.md) |
| C8 | Can Weber's three-café proof matrices be integral beyond horizon five? | **Yes at horizon six.** An integer certificate attains the exact truncated value. Existence at every horizon remains open. [Weber's question][weber] · [Certificate investigation](notes/integer-certificates.md) |
| R1 | For which sizes does an unnamed river strictly help the **mean**? | No change at $1+1$ and a strict gain at $2+2$. At $3+3$ the mean lies between 4.2707234845 and 5.177348. Its comparison with the unrestricted ordinary six-café optimum remains open. [Alpern, Problem 6][alpern] · [River intervals](notes/river-attempts.md) |
| R2 | How does the mean depend on $m$ equal banks of $r$ cafés? | Projection gives quantitative comparisons under divisibility in both parameters. Exact general values remain open. [Alpern][alpern] · [Projection argument](notes/river-attempts.md#comparisons-for-general-equal-partitions) |
| R3 | What is the exact $2+2$ river mean? | It is at least 3.210521669 and less than 3.513715. The upper bound already establishes strict information value. [Exact upper law](notes/four-cafe.md) · [Lower certificate](notes/river-attempts.md#lower-certificates-for-unrestricted-river-policies) |
| R4 | Which unequal bank sizes allow coordination? | If one part of size $r$ is identifiable and every other size is divisible by $r$, the value is exactly $M_r$. This gives $2$ for $2+4$ and $8/3$ for $3+6$. Remaining partitions need further analysis. [Alpern's observation][alpern] · [Proof](notes/river-attempts.md#unequal-banks-with-an-identifiable-part) |
| D1 | What is the optimal success probability by $\alpha n$ for $1<\alpha<4$? | The [limiting curve exists](notes/asymptotic-limit.md#deadline-and-truncated-time-objectives). Near $4$, writing $\delta=4-\alpha$, limiting failure is bounded below by a constant times $\delta^{5/2}$ and is attainable at order $O(\delta)$. [Dani et al., §5][dhmr] · [Bounds and constructions](notes/deadline-attempts.md#d1-bounds-from-below-and-above-the-failure-curve) |
| D2 | How fast can failure decay above $4n$? | For any fixed $A>0$, $O_A(n\log\log n)$ visits suffice for failure at most $n^{-A}$. Optimal decay at a fixed linear deadline remains open. [Original question][dhmr] · [Repetition bound](notes/deadline-attempts.md#d2-failure-above-four-times-the-number-of-cafés) |
| D3 | Can a linear-length rendezvous code have polynomially many schedules? | Induced matchings give $\exp(\Omega_\alpha(\log n/\log\log n))$ schedules by $\alpha n$ for every fixed $\alpha>4$. This exceeds every fixed power of $\log n$. A fixed positive power of $n$ remains open. [Definition and question][dhmr] · [Construction](notes/deadline-attempts.md#d3-rendezvous-codes-from-induced-matchings) |
| V1 | With three cafés and independent detection probability $q$, is Anderson–Weber still optimal? | It is optimal among all independently redrawn two-visit block laws. With arbitrary history its mean $3/q-1/2$ is within half a visit of the optimum. [Weber, §4][weber4] · [Bounds](notes/overlooking.md) |
| V2 | At each larger size, can one policy be optimal for every detection probability? | For distinct homes the unrestricted optimum has leading rare-detection term $n/q$. In the Anderson–Weber family the limiting criterion forces wait probability $1/n$. A universal unrestricted optimizer is unknown. [Anderson–Weber, §5(5)][aw] · [Derivation](notes/overlooking.md#andersonwebers-conjecture-on-missed-meetings-at-larger-sizes) |
| M3 | Do visible start marks strictly improve the mean at every size? | Optional information weakly helps. It gives equality at two and strict improvement at three and four. At four, an explicit marked law has mean meeting day at most $13/4$. [Pick, Chapter 8][pick] · [Comparisons](notes/markers.md#does-it-help-to-have-a-marker) |
| M4 | Is there a size beyond which optimal marked players must sometimes wait initially? | For a natural no-return continuation the exact conditional mean after introducing initial wait probability $p$ is $n-1+p^2$. The proposed threshold needs a different continuation if it exists. [Pick, Chapter 8][pick] · [Calculation](notes/markers.md#does-a-positive-initial-wait-probability-become-necessary) |
| M5 | How many markers help, and should they be placed later? | For odd $n$, distributing $n-1$ markers equally and searching in two phases guarantees a unique focal café by a deterministic deadline. Optimal expected time and any gain from delayed placement are open. [Pick, Chapters 6 and 8][pick] · [Placement proof](notes/markers.md#how-many-tokens-and-when-should-they-be-placed) |

## Other finite-café questions

Alpern's Problems 7–10 concern several search spaces. The entries here fix finite variants so that the payoffs and information are explicit. [Alpern's survey][alpern]

| ID | Question | Result and limit |
| --- | --- | --- |
| E1 | How soon can $k$ friends produce a first pair, or a simultaneous meeting of all $k$? | Occupancy bounds give the first two terms of the optimal first-pair mean when the one-day collision probability tends to one. The all-player objective and sticky groups have different dynamics. [Bounds](notes/other-variants.md#more-than-two-players) |
| E2 | What is the minimax mean with an unknown starting offset? | It is 2 at two cafés and lies in $[M_n,n]$ generally, counting from the later arrival. [Argument](notes/other-variants.md#different-starting-times) |
| E3 | What if the success condition is a relation between cafés? | For $m$ equal groups the same-group value is exactly $M_m$. The different-group value is exactly $m/(m-1)$ for $m\ge2$. [Every-deadline proof](notes/other-variants.md#success-without-occupying-the-same-café) |
| E4 | When should players stop if the other might be absent? | A posterior cutoff solves the uniform-visit model. On two cafés it optimizes over every movement law with a common predetermined deadline under the stated visit costs. [Stopping calculation](notes/other-variants.md#when-should-the-players-give-up) |

## Reproduce the certificates

From the repository root with Python 3.10 or later and NumPy installed, run the following. The full asymptotic check evaluates Du's baseline as well as the modified schedules. The remaining proofs are in the linked notes.

```sh
for checker in certificates/verify*.py; do python3 -B "$checker" || exit 1; done
python3 certificates/verify_asymptotic.py --full
```

The 220-component certificate also runs through both outward-rounded auditors in Du’s original ZIP. [Full replay commands](notes/asymptotic-strategy.md#reproduction)

[alpern]: https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=4
[aw]: https://doi.org/10.2307/3214827
[weber]: https://doi.org/10.1287/moor.1110.0528
[weber4]: https://www.statslab.cam.ac.uk/~rrw1/research/K3%20revised.pdf#page=11
[du]: https://arxiv.org/html/2612.11388v1
[cfk]: https://arxiv.org/abs/2604.02058
[cfk5]: https://arxiv.org/html/2604.02058v3#S5
[dhmr]: https://arxiv.org/abs/1609.01582
[bg]: https://doi.org/10.1002/nav.1044
[pick]: https://jscholarship.library.jhu.edu/server/api/core/bitstreams/7fe3fe14-33c1-4f06-9604-4a4f88f76106/content#page=60
