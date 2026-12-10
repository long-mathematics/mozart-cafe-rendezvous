# Rendezvous by a deadline

Dani, Hayes, Moore and Russell ask how quickly two players with private labels can meet by a prescribed deadline. On the complete graph the relative labeling is a uniform permutation. On the hypercube it is a uniform graph automorphism and each player may wait or move one edge in a step. Both players independently draw from the same agreed distribution of schedules. Time counts visits. Players may start at their chosen homes on day zero. Counting that visit costs at most one extra day. Write $F_n(T)$ for the infimum failure probability on the complete graph. [Definitions, theorems and open questions](https://arxiv.org/abs/1609.01582)

## D4. A hypercube strategy meeting by twice the number of vertices

**Theorem.** On the $d$-dimensional hypercube, with $n=2^d$, there is a classical symmetric strategy with failure probability $o(1)$ by $2n$ visits as $d\to\infty$. This refutes the proposed extension of the complete graph's $4n$ lower threshold to the cube. The optimal cube constant remains undetermined. The union bound gives a lower bound of $n-o(n)$ visits for success with probability $1-o(1)$. [Graph model in §4 and conjecture in §5](https://arxiv.org/pdf/1609.01582)

Each player chooses a home, the origin of their own cube coordinates. Every relative automorphism has the form $x\mapsto u\oplus\sigma x$ for a translation $u$ and a coordinate permutation $\sigma$. The Hamming distance $H$ between the two homes is the same in both frames. Its distribution is $`\mathop{\mathrm{Bin}}\nolimits(d,1/2)`$ because the relative automorphism sends either home to a uniform vertex. Neither player observes $H$. The protocol specifies in advance which distances each player searches for in each time slot.

**Distance classes.** Take $k=\lceil 2\log_2 d\rceil$ free coordinates and freeze the other $d-k$ coordinates to partition the cube into subcubes of $2^k$ vertices. Work with sufficiently large $d$ so $k<d$. Assign each subcube the Hamming weight $A$ of its frozen vector. Every vertex in it has full weight in $[A,A+k]$. A uniform vertex has $`A\sim\mathop{\mathrm{Bin}}\nolimits(d-k,1/2)`$.

Use $s=1+\lfloor(\log_2 d)/4\rfloor$ player types and let $m=2^{s-1}\le d^{1/4}$. Partition the possible frozen weights into $m$ successive intervals. For $1\le j<m$, end interval $j$ at the first integer where the cumulative binomial probability reaches $j/m$. The largest atom $a$ of this binomial is $O(d^{-1/2})$ by the central binomial coefficient estimate, so each interval has mass at most $1/m+a$. In particular the cut points are distinct for all large $d$. Label the $m$ intervals bijectively by bit vectors $`v\in\{0,1\}^s`$ with $v_1=0$, in a fixed order known to both players. Each $v$ defines a tournament on the types. For $i\ne j$, set
```math
R_{ij}(v)=\mathbf 1_{i>j}\mathbin{\oplus} v_i\mathbin{\oplus} v_j,
```
where $\oplus$ is addition modulo two. Orient $i\to j$ when $R_{ij}=0$. Opposite entries are complementary. For each $i$, the off-diagonal row $(R_{ij}(v))_{j\ne i}$ takes each of its $m$ possible values exactly once. Indeed the row determines all differences $v_i\oplus v_j$, and $v_1=0$ fixes the whole vector.

If $H$ is farther than $k$ from every cut point, both players assign the other home the same tournament. Indeed, their possibly different frozen weights both belong to $[H-k,H]$. The probability of any exception is $O(m(k+1)/\sqrt d)=o(1)$ by the maximum-atom bound for $H$ and a union bound. No agreement on the identities of the free coordinates is required.

**The schedule.** Each player independently chooses a uniform type $i\in[s]$. Use one synchronized slot for each bit vector $`z\in\{0,1\}^s`$. Type $i$ waits at home throughout every slot with $z_i=0$. If $z_i=1$, it visits all subcubes whose tournament row for $i$ equals $(z_j)_{j\ne i}$, writing $0$ at $j$ for an arrow $i\to j$ and $1$ for $j\to i$. Each such tour starts and ends at home. Slot order and lengths are common to all players.

For distinct chosen types $i,j$ and a common tournament for the other home, suppose its edge is $i\to j$. Type $i$ visits the other home during a slot whose $`j`$ th bit is zero. Type $`j`$ waits at that home for the entire slot. If the arrow is $j\to i$, the roles are reversed. Thus failure is at most $1/s+O(m(k+1)/\sqrt d)=o(1)$.

**Time and legal moves.** Each row pattern belongs to exactly one distance interval. Its binomial mass bounds the total number $V$ of vertices visited by one type in one active slot by
```math
V_* = \frac{n}{2^{s-1}}(1+ma).
```
A single subcube has a Gray Hamiltonian path of $2^k-1$ edges. Join these paths, starting and ending at home, by paths of at most $d$ edges each. For $V/2^k$ subcubes, at most $V+(V/2^k+1)d$ steps suffice. Use $\lceil V_*(1+d/2^k)+d+1\rceil$ visits per slot, padding at home as needed. Summing over all $2^s$ slots gives $2n+o(n)$ visits since $ma=o(1)$, $d/2^k=o(1)$ and $2^s d=o(n)$.

Finally, at any prescribed time, for fixed private paths, the probability of a meeting is $1/n$ by vertex transitivity under the uniform relative automorphism. The union bound over the $o(n)$ discarded final visits proves the claim at exactly $2n$. It also gives the lower bound in the theorem.

**Optimality for meetings at a home.** This construction guarantees a meeting at one of the two homes except on an event of vanishing probability. Suppose a symmetric protocol specifically aims to meet at a home. Let $p_t$ be its marginal probability of occupying its own home at date $t$ on a pre-sampled path. Equal initial homes have probability $1/n$. If the homes differ, exactly one player must have left home for a successful home meeting. Conditional on both private paths, a moving player's specified vertex matches the waiting home with probability $1/n$ under the uniform relative automorphism. Taking the union bound gives a probability at most $1/n+\sum_{t=1}^T 2p_t(1-p_t)/n\le1/n+T/(2n)$ of ever meeting at either home. Thus a strategy that guarantees such a meeting with probability tending to one needs at least $(2-o(1))n$ visits. Strategies that rely on meetings away from both homes could still improve the unrestricted constant.

## D3. Rendezvous codes from induced matchings

A graph on $N$ vertices supplies $N$ time slots. Suppose its edges partition into $s$ induced matchings $M_i$ of $r$ edges each. An induced matching has no additional graph edges among its endpoints. Schedule $i$ assigns a different non-home café to each of its $r$ edges, visiting that café at both endpoints, and waits at home at every other time. Add one common home visit. For $i\ne j$, each edge in $M_i$ has at least one endpoint outside the endpoints of $M_j$. Thus $i$ visits each non-home café while $j$ waits at home. The common visit covers home as well. This gives an $(r+1)$-café code of $s$ schedules in $N+1$ visits, with the witness required for every ordered pair in Definition 6. [Original code definition](https://arxiv.org/pdf/1609.01582#page=6)

More generally, for $n$ cafés use $b=\lceil(n-1)/r\rceil$ copies of the graph and a single common home visit. Give each copy a fresh group of up to $r$ non-home cafés, sending excess edge labels in the last copy to home. The length is $bN+1$. Two independent uniform schedules drawn from the code fail with probability exactly $D_n/(n!s)$, where $D_n$ is the derangement number. Distinct rows guarantee a meeting. Identical rows visit every label and meet exactly when the relative permutation has a fixed point.

**A construction for every fixed $\alpha>4$.** Goel, Kapralov and Khanna constructed bipartite graphs with induced matchings occupying an arbitrarily close fraction below one quarter of their total vertices. The following torus version of their low-intersection direction construction makes the rendezvous parameters explicit. [Goel, Kapralov and Khanna, Lemma 7.1](https://people.csail.mit.edu/kapralov/papers/matching-covers.pdf#page=14) · [Fox, Huang and Sudakov, §1](https://doi.org/10.1112/blms.12005)

Choose $0<\eta<1$ with $4/(1-\eta)<\alpha$. For an integer $d$ set $k=\lfloor\eta d/8\rfloor$, $h=\lceil\eta k\rceil$ and $\ell=k-h+1$. There is a family of $s=\exp(\Omega_\eta(d))$ distinct $k$-subsets of $[d]$ with pairwise intersections of size $<h$. For a fixed $k$-set and a random $k$-set, the chance that they overlap on at least $h$ elements is at most
```math
\binom{k}{h}(k/d)^h\le(e/8)^h.
```
Repeatedly retaining one set and removing all of its incompatible neighbors, including itself, therefore retains at least $(8/e)^h$ sets.

Use two copies $L,R$ of $G=(\mathbb Z/(2k))^d$, giving $N=2(2k)^d$ vertices. For each retained set $S$, join $Lx$ to $R(x+\mathbf1_S)$ when $\sum_{j\in S}x_j\bmod 2k$ lies in $`I=\{0,\ldots,\ell-1\}`$. This is a matching $M_S$ of $r=\ell(2k)^{d-1}$ edges. Its two endpoint sets have sums in $I$ and $I+k$, respectively. An edge of a different matching from a left endpoint of $M_S$ adds $u=|S\cap S'|\le h-1$ to this sum. Since $\ell-1+u\le k-1$, it cannot end at a right endpoint of $M_S$. Thus all the matchings are induced in their union.

For each sufficiently large $n$, take the largest $d$ with $N\le\sqrt n$. Since $\log N=d\log d+O_\eta(d)$, this choice has $d=\Theta(\log n/\log\log n)$. The copied code has length at most
```math
\frac{4k}{\ell}(n-1)+N+1\le\alpha n
```
eventually, and size at least $\exp(c_\alpha\log n/\log\log n)$ for a fixed $c_\alpha>0$. This exceeds every fixed power of $\log n$. The bound obtained here has a vanishing exponent as a power of $n$. The polynomial-size question for linear length remains open in the sources identified.

In the restricted family where every non-home label occurs twice and the other row always waits at its designated home for the code witness, the matchings interpretation is also necessary. Join the two occurrences of each non-home label. A repeated edge between two rows or any foreign edge entirely among a row's matched endpoints would contradict the witness. Fox, Huang and Sudakov prove that when $r=N/4$ the number of such induced matchings is at most $(6+o(1))\log_2 N$. This gives a boundary obstruction for these parameters in this family. [Theorem 1.3](https://doi.org/10.1112/blms.12005)

## D2. Failure above four times the number of cafés

For every fixed $\alpha>4$ the preceding code proves
```math
F_n(\lfloor\alpha n\rfloor)\le\exp(-c_\alpha\log n/\log\log n).
```
With $q$ independently chosen code blocks, failure requires equal schedule choices in every block, so it has probability at most $s^{-q}$. The same relative labeling may be kept throughout. For every fixed $A>0$, $O_A(n\log\log n)$ visits suffice for failure at most $n^{-A}$, by fixing, for example, $\alpha=5$. This improves the $O(n\log n/\log\log n)$ repetition bound given in the original question. The optimal decay rate remains undetermined. [Open question in §5](https://arxiv.org/pdf/1609.01582#page=18)

## D1. Bounds from below and above the failure curve

For every fixed $\alpha\ge0$, $F(\alpha)=\lim_{n\to\infty} F_n(\lfloor\alpha n\rfloor)$ exists. This follows by transferring finite private words across catalogue sizes. The upper and lower estimates below therefore bound a single limiting curve. [Dilation proof for deadline objectives](asymptotic-limit.md#deadline-and-truncated-time-objectives)

**Near four from below.** For $0<\delta\le1$, $\alpha=4-\delta$, and an absolute constant $`C=128+4\pi\,8^{3/2}`$,
```math
\liminf_{n\to\infty} F_n(\lfloor\alpha n\rfloor)
\ \ge\ C^{-1} e^{-\alpha}\delta^{5/2}.
```
The source's explicit universal lower bound is $e^{-4+\delta/2}\delta^4/4096$. [Dani et al., Lemma 2 and Theorem 2](https://arxiv.org/pdf/1609.01582#page=9)

To see the refinement, call a visit waiting if its label appears more than $n^{2/3}$ times in the truncated schedule, following the source's Definition 4. In its Lemma 2, $b$ and $c$ count respectively the times when only the first or only the second player waits. Its bound, with the number of mutually wandering steps bounded by $T$, gives failure at least $`e^{-T/n}\mathbb E[(1-b/n)_+(1-c/n)_+]-o(1)`$, uniformly over the schedule law. Divide waiting fractions into bins of width at most $w=\delta/(4\alpha)$ on either side of $1/2$, counting the bins on each side from zero outward. Condition both independent schedules on belonging to bin $j$ on the same side. They are still iid. Write $p$ for the conditional mean waiting fraction. The expected value of $b$ (and of $c$) is at most $Tp(1-p)$ by concavity of $x(1-x)$ applied to the per-time waiting probabilities. Also $|b-c|\le Tw$ as this difference is the difference of total wait counts. Therefore
```math
\mathbb E\max(b,c)\le T p(1-p)+Tw/2.
```
Bound the product below by $(1-\max(b,c)/n)_+^2$ and apply Jensen's inequality. Since $|p-1/2|\ge jw$, the conditional failure is at least $e^{-\alpha}(a+\alpha j^2w^2)^2-o(1)$, where $a=\delta/8$. There are finitely many bins for fixed $\delta$. For bin probabilities $p_I$, the same-bin squared masses $p_I^2$ multiply these lower bounds. Cauchy–Schwarz and comparison of a decreasing sum with its integral give
```math
\sum_I(a+\alpha j(I)^2 w^2)^{-2}
\le 2a^{-2}+2\int_0^\infty (a+\alpha w^2 x^2)^{-2}\,dx
= 2a^{-2}+\frac{\pi}{2a^{3/2}\sqrt\alpha\, w}
\le C\delta^{-5/2}.
```
Using $\sum_I p_I=1$ proves the claim.

**An attainable curve.** For any odd $s=2k+1\ge3$, there are strategies of asymptotic failure at most $1/(es)$ by $\alpha_s n$ visits, where $\alpha_s=4s/(s+1)$. Use the Kneser graph on the $k$-subsets of $[s]$, with disjoint sets adjacent. Partition edges by their single missing element $i$. On the vertices avoiding $i$, each subset is adjacent only to its complement in $`[s]\setminus\{i\}`$, giving an induced matching. Here $N=\binom{s}{k}$ and $r=\tfrac12\binom{2k}{k}$, whence $N/r=\alpha_s$. The copied D3 construction has length $\alpha_s n+O_s(1)$ and failure exactly $D_n/(n!s)$. Removing the last $O_s(1)$ visits costs at most $O_s(1/n)$ by the union bound. This gives, for instance, failure at most $1/(3e)+o(1)$ by $3n$, and failure $O(\delta)$ as the constant $4-\delta$ approaches four. The exact curve for $1<\alpha<4$ remains open. [Kneser construction in Fox, Huang and Sudakov, proof of Theorem 1.2](https://doi.org/10.1112/blms.12005)

## Finite checks

From the repository root run `python3 certificates/verify_deadlines.py`. It verifies ordered witness sets for Kneser and torus schedules, including the last partially used copy. For the cube it constructs legal walks and checks the tournament guarantee directly over every relative isometry of a small cube. These finite checks exercise the constructions. The asymptotic estimates follow from the arguments above.
