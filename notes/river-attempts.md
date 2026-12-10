# Rendezvous with a known partition

Write $P(m,r)$ for the least expected meeting day with $m$ unnamed banks of $r$ unnamed cafés each, and $M_N$ for the ordinary value on $N$ cafés. Here “least” denotes an infimum. The players see the partition before the first visit. They use a common strategy with independent private randomness. Define $D_G(h)$ as the greatest probability of meeting within $h$ visits when the private labels are related by a uniform element of the symmetry group $G$. Alpern asks whether the partition strictly improves the expected meeting day and explicitly mentions unequal parts. The deadline comparisons below are separate questions suggested by that model. [Alpern, Problem 6, pp. 226–227](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=4) · [Dani, Hayes, Moore and Russell on the deadline objective](https://arxiv.org/abs/1609.01582)

## Expected meeting day for two banks

| Cafés per bank | Lower bound | Upper bound | Comparison with the ordinary optimum |
| --- | ---: | ---: | --- |
| 1 | 2 | 2 | Equality. Every permutation preserves the partition. |
| 2 | 3.210521669 | 3.513715 | Strict improvement. Du's ordinary lower bound exceeds 3.520020. The exact river value is open. |
| 3 | 4.2707234845 | 5.1773473425 | The river policy beats every ordinary Anderson–Weber policy. Whether it beats the ordinary optimum is open. |

The lower endpoints in the last two rows come from five-day prefixes. At six sites the stronger endpoint uses the exact optimum after relaxing the continuation to a common coordinator. [Exact-probe certificate](cache-probe-bound.md) The four-café upper certificate and comparison are given separately. The six-café upper certificate is described below. [Four-café comparison](four-cafe.md#two-cafés-on-each-bank) · [Du, Theorem 1.2](https://arxiv.org/html/2612.11388v1#S1) · [River bound checker](../certificates/verify_river.py)

## Three visits at four and six cafés

The first two deadlines have the same optimum under every transitive café symmetry group on $N$ sites. On day one the success probability is $1/N$. For two visits, let $p_{xy}$ be one player's probability of visiting $x$ and then $y$ in a common physical coordinate system. The probability of coincidences on both days is $\sum_{x,y}p_{xy}^2\ge 1/N^2$. Inclusion–exclusion bounds success by $2/N-1/N^2$, attained by independent uniform choices at both visits.

At three visits the six-café river game has a strict advantage. Its exact success probability is $13/30$, exceeding the ordinary optimum $131/306$ by $4/765$. This is the *earliest* deadline at which the six-café partition helps. For four cafés the partition still gives equality at this deadline.

| Game | Greatest three-visit success | One attaining law on visit words |
| --- | ---: | --- |
| Ordinary four | $41/68$ | $000$ with weight 5 and $012$ with weight 12 |
| Two banks of two | $41/68$ | $000$ with weight 5 and each of $012,021,023$ with weight 4 |
| Ordinary six | $131/306$ | $000$ with weight 11 and $012$ with weight 40 |
| Two banks of three | $13/30$ | $003,012,030,033$ with weights $1,2,1,1$ |

Each player draws a word with probability proportional to its weight and gives the sites a fresh uniform private labeling consistent with the bank sizes. In the river rows, labels $0,\ldots,r-1$ form the first private bank.

Here is an exhaustive rational proof of the upper bounds on success. Fix a private visit word on three days along the hypothetical path of failures. Every strategy induces a distribution $x$ on such words up to relabeling. Let $C_{ij}$ count relative labelings for which words $i,j$ miss on all three days. It is a symmetric matrix, since inversion exchanges the two words. Failure has probability $x^\mathsf TCx/|G|$. The ordinary games have five word orbits each. The river games have ten and eleven, respectively.

A minimizer with the fewest positive coordinates has a support $S$ on which it solves $C_Sx=v\mathbf1$ and $\mathbf1^\mathsf Tx=1$. The associated bordered system is nonsingular. Indeed, a nonzero null vector $(d,u)$ would satisfy $C_Sd=u\mathbf1$ and $\mathbf1^\mathsf Td=0$. Multiplying the first equality by $x^\mathsf T$ gives $u=d^\mathsf TC_Sx=0$. Moving along $d$ to the boundary would preserve the objective and shrink the support. Enumerating all nonempty supports, solving each nonsingular system in rational arithmetic, and taking the smallest value with positive coordinates therefore gives the global minimum. The checker implements the enumeration and prints an attaining law in all four cases. [Three-visit checker](../certificates/verify_river_deadline.py)

## A ten-visit policy for two banks of three

On day one each player chooses a uniform home café. After an initial miss the homes remain distinct and fixed. Each player labels the home 0, labels its two bankmates 1 and 2 in random order, and independently labels the opposite bank 3, 4 and 5 in random order. Each draws a ten-visit word from the table with probabilities given by the integer weights divided by 10,000. After a failed block each redraws all labels except the home and draws a new word. There are 51 positive-weight words. The search varied the weights of schedules made of two five-visit blocks, each of which waits at home or tours all five other cafés. The certificate only uses the recorded integer weights. [Six-café strategy](../certificates/river-six-upper.csv)

For either possible relation between the fixed homes, the fresh labelings make the relative permutation uniform on the corresponding subset of the 72 bank-preserving permutations, including bank interchanges. Let $N$ be the total weight of word pairs and relative labelings, $A$ the summed duration of the block up to meeting or its end, and $B$ the mass that fails. Renewal gives the mean additional time $A/(N-B)$ for each fixed relation.

| Home relation | Relative labelings | $A$ | $B$ | $N$ |
| --- | ---: | ---: | ---: | ---: |
| Distinct, same bank | 24 | 10,952,855,353 | 213,790,238 | 2,400,000,000 |
| Opposite banks | 36 | 16,420,863,246 | 325,462,106 | 3,600,000,000 |

Write $E_s,E_o$ for the two conditional means. The displayed policy has mean

$$
1+\tfrac26 E_s+\tfrac36 E_o
=\frac{2527072666452561851}{488101821129662811}
<5.177347343.
$$

For comparison, let $p$ be the probability of waiting in one ordinary five-visit Anderson–Weber block and $q=1-p$. Its expected duration and failure probability conditional on an initial miss are

$$
a=5p^2+6pq+\frac{2201}{600}q^2,\qquad
b=p^2+\frac{265}{600}q^2.
$$

A mixed waiting and touring pair always meets at a uniform visit. For two tours, enumeration of the 600 permutations sending one home to a different site gives first-hit counts $96,78,64,53,44$ and 265 failures. The ordinary policy has mean $1+5a/[6(1-b)]$ for $p<1$. To show that this exceeds 5.21, multiply the difference by $36000(1-b)$. The resulting polynomial $298549p^2-173978p+25429$ has positive leading coefficient and negative discriminant. At $p=1$ the mean is infinite. More general ordinary policies can improve on this family, and the unrestricted comparison at six cafés remains unresolved. [Anderson and Weber](https://doi.org/10.2307/3214827) · [Cembrano, Fischer and Klimm](https://arxiv.org/abs/2604.02058) · [Exact calculation](../certificates/verify_river.py)

## Lower certificates for unrestricted river policies

Fix the two players' entire privately sampled no-meeting paths. The relative labeling remains uniform in $G$. Consider an ordered pair of five-visit prefixes. Before a given visit, let $S\subseteq G$ be the labelings still surviving. That visit contributes $|S|$ to the summed duration and removes every labeling under which the two prescribed sites coincide. Starting after the five visits, put $k=|S|$ and $`b=\max_{x,y}|\{g\in S:g(y)=x\}|`$. Every later visit can eliminate at most $b$ of the original $k$ possibilities. The remaining summed duration is therefore at least $`k+(k-b)_++(k-2b)_++\cdots`$, taken as zero if $S$ is empty. This grants the continuation access to both histories and is valid for every actual continuation.

Let $C_{ij}$ be this integer lower bound, including the five visits, for prefix orbits $i,j$. If the orbit distribution of one player is $x$, then the full mean is at least $x^\mathsf TCx/|G|$. The two downloadable integer matrices $L$ certify an entrywise inequality

$$
C/|G|-LL^\mathsf T/10^{10} \ \ge\ \lambda\mathbf1\mathbf1^\mathsf T.
$$

Indeed the verifier obtains $\lambda$ by taking the minimum entry on the left. Its quadratic form on a probability vector is at least $\lambda$, since $`\|L^\mathsf Tx\|^2\ge0`$. The resulting bounds are $3210521669/10^9$ for two cafés per bank and $127254607213/30000000000$ for three. Orbit representatives are the lexicographically smallest words under $G$, listed in increasing order. There are 136 and 211 respectively. The Gram factors came from a numerical semidefinite optimization followed by rounding. The bounds follow from integer arithmetic on the saved factors. [Four-café factor](../certificates/river-four-lower-gram.csv) · [Six-café factor](../certificates/river-six-lower-gram.csv) · [Exact checker](../certificates/verify_river.py)

## Comparisons for general equal partitions

Each player may sample an entire no-meeting path in advance and independently randomize the private labels. In physical coordinates the two paths are independent draws from one law invariant under the partition symmetry group. Conversely, every such law can be played through private random relabeling.

For positive integers $m,r,k,\ell$,

$$
P(mk,r\ell)\ \ge\ P(m,r)+\frac{1}{mr}-\frac{1}{mkr\ell}.
$$

To prove this, group the $mk$ banks in arbitrary lots of $k$ and split each original bank into $r$ color classes of $\ell$ sites. Project a café to its lot and color. Every permutation of the projected banks, with any independent permutation of colors within each projected bank, lifts to a permutation of the original banks and their sites. Thus the projected paths are independent draws from an admissible $P(m,r)$ law. A physical meeting implies a projected meeting. On the event of a projected-only day-one meeting, the two meeting days differ by at least one. Its probability is $1/(mr)-1/(mkr\ell)$, since each day's physical and projected locations are uniform. Taking the infimum proves the claim. This extends the quotient argument for ordinary café counts in Du's §7. [Du, comparisons across graph sizes](https://arxiv.org/html/2612.11388v1#S7)

In particular $P(m,r)\le M_{mr}$ by ignoring the partition. Projection to bank and to within-bank color gives

```math
P(m,r)\ \ge\ \max\left\{M_m+\frac1m-\frac1{mr},\ M_r+\frac1r-\frac1{mr}\right\}.
```

There is also an elementary bound depending only on the total $N=mr$. Let $Z$ be the number of coincidences in the first $t$ visits on the independently sampled paths. Then $\mathbb EZ=t/N$, and each pair of distinct dates contributes at least $1/N^2$ to $\mathbb E\binom Z2$ by Cauchy–Schwarz on the one-player two-visit law. For $t\ge1$, the inequality $(z-1)_+\ge(2/t)\binom z2$ holds for every integer $0\le z\le t$. Hence

$$
\Pr(T>t)=1-\mathbb EZ+\mathbb E(Z-1)_+
\ \ge\ 1-\frac tN+\frac{t-1}{N^2}.
$$

Summing at $t=0,\ldots,N$, using $\Pr(T>0)=1$, yields $P(m,r)\ge N/2+1-1/(2N)$. The five-visit certificates strengthen this bound for the two small river games.

## Unequal banks with an identifiable part

Alpern observes that unequal bank sizes can give the players a common way to choose a bank. Suppose a unique bank has size $`d`$ and all other bank sizes are multiples of $`d`$. Then the exact expected meeting day is $M_d$. Both players can restrict their visits to the identifiable size-$`d`$ bank, giving the upper bound. For the lower bound, color every bank as evenly as possible with $`d`$ colors, putting exactly its size divided by $`d`$ cafés in each color. Every common permutation of the colors lifts to a within-bank permutation in every bank. The projected color paths are therefore independent draws from an ordinary $`d`$-café law, and a physical meeting implies a color meeting. The games with bank sizes $2+4$ and $3+6$ have exact values $2$ and $8/3$. A unique singleton gives a meeting on day one. This conclusion uses the availability of bank sizes before that visit. [Alpern's unequal-part observation](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=5) · [Ordinary two- and three-café values](https://doi.org/10.1287/moor.1110.0528)
