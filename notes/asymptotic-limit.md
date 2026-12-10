# A dilation theorem for symmetric rendezvous

Let a private word prescribe visits on the path of consecutive failures. The two players sample independent words from the same law. A uniform random permutation identifies their private labels. Write $\tau_n$ for the first meeting day and $M_n=\inf\mathbb E\tau_n$. Choosing a uniformly random location independently each day has mean $n$, so $M_n\le n$.

**Theorem.** The unrestricted sequence $M_n/n$ converges. Consequently Du's published bounds enclose a single number $c$, with $0.811543515639636275397644040430\le c\le0.828459808205237729670730180473$. A revised strategy lowers the upper endpoint to $0.828454765683553383617358951248$. The dilation also gives a limit for the optimal probability of meeting by $\lfloor\alpha n\rfloor$ for every fixed $\alpha\ge0$. [Du, Theorem 1.1](https://arxiv.org/html/2612.11388v1#S1) · [Revised strategy and certificate](asymptotic-strategy.md)

### Transferring a private word between sizes

Fix a positive integer $K$, a base size $m$, and $H=Km$. For each length-$`H`$ private word, call a label frequent if it occurs more than $m^{2/3}$ times in that word. All its occurrences have the same classification. For a fixed pair of words and prefix of $j$ visits, write $b_i(j)$ for the number of distinct rare labels tested against the first word's frequent label $i$, and $c_i(j)$ for the analogous count in reverse. Let $z(j)$ count the distinct ordered pairs of rare labels tested. Set

$$
D_m(j)=\prod_i(1-b_i(j)/m)\prod_i(1-c_i(j)/m)\exp[-z(j)/m].
$$

Du's uniform distinct-test lemma gives an error $\eta_m(K)\to0$ as $m\to\infty$, simultaneously for all word pairs and prefixes, between $D_m(j)$ and the probability that their relative permutation survives through $j$. [Du, Lemma 2.2](https://arxiv.org/html/2612.11388v1#S2)

For target size $N\ge m$, put $q=\lfloor N/m\rfloor$. In each player's private labeling use $m$ disjoint groups of $q$ locations, one group per base label. Index locations in each group by $1,\ldots,q$. During the $q$ visits representing a base day, replace a frequent visit to label $i$ by $q$ visits to $(i,1)$, and replace a rare visit to $i$ by the ordered scan $(i,1),\ldots,(i,q)$. Every visit to a given rare label uses the same order. The groups are private. The shared clock synchronizes the scans, while the relative permutation hides which physical sites the clone indices represent. The expanded word is a deterministic function of one player's sampled word, so independent application retains the independent common-law requirement.

For fixed $m,H$ and sufficiently large $N$, every used frequent anchor is frequent under the $N^{2/3}$ threshold, since it occurs at least $q$ times. Each clone of a rare label occurs at most $H$ times and hence is rare. At the boundary after the first $j$ blocks the fine counts are exactly $q b_i(j),q c_i(j),q z(j)$. Indeed a new mixed test scans the entire corresponding group. An ordered rare pair $(i,k)$ tests the $q$ ordered clone pairs $((i,r),(k,r))$ for $1\le r\le q$. Repeating $(i,k)$ repeats those tests and distinct base pairs occupy disjoint product cells. The remaining $N-mq$ labels are unused. For the classification in Du’s lemma one may pad the fine word from $Hq$ to $KN$ with $K(N-mq)<Km$ visits. For fixed $K,m$ this preserves the fine classifications for all large $N$. Applying the lemma at the block boundaries, and taking $N\to\infty$ at fixed $m,H$, gives

$$
\Pr(\tau_N>jq\mid x,y)\longrightarrow D_m(j),\qquad 0\le j\le H.
$$

There are finitely many base words at fixed $m,H$. Thus, for any base prefix law and its dilation, writing $S_m(j)=\Pr(\tau_m>j)$, we have

$$
\limsup_{N\to\infty}\max_{0\le j\le H}
\left|\Pr(\tau_N>jq)-S_m(j)\right|\le\eta_m(K).
\tag{1}
$$

The comparison takes $N$ to infinity for each fixed base size $m$.

### Expected time

Take an infinite base law with $\mathbb E\tau_m\le M_m+1$ and dilate its prefix. After $Hq$ failed visits, switch to independent uniform visits. The mean additional time is exactly $N$, even given past failures and the relative permutation. Survival is decreasing within a block, so the tail-sum formula and (1) yield

$$
\begin{aligned}
\limsup_{N\to\infty}M_N/N
&\le m^{-1}\sum_{j=0}^{H-1}S_m(j)+S_m(H)+(H/m+1)\eta_m(K)\\
&\le (M_m+1)/m+(M_m+1)/(H+1)+(K+1)\eta_m(K).
\end{aligned}
$$

Here $S_m(H)\le\mathbb E\tau_m/(H+1)$ uses integer-valued meeting time. Let $m$ tend to infinity along a subsequence realizing $\liminf M_m/m$, with $K$ a fixed positive integer. Since $M_m\le m$, this gives $\limsup M_N/N\le\liminf M_m/m+1/K$. Letting $K\to\infty$ proves existence.

### Deadline and truncated-time objectives

At a single day the meeting probability is $1/n$ before conditioning on failure, even with the two private words fixed. Consequently survival changes by at most $1/n$ per day. For a deadline $\alpha$, take $K>\alpha+1$ and $j=\lfloor\alpha m\rfloor$. The difference between $jq/N$ and $\alpha$ has limiting absolute value at most $1/m$. A base prefix may be completed arbitrarily through $H$ before classifying it. Formula (1) and the single-day bound show that a base law's deadline survival can be reproduced at size $N$, in the iterated limit, to within $\eta_m(K)+1/m$. Applying this to base optimizers on a subsequence realizing the lower limit proves convergence of $\inf\Pr(\tau_n>\lfloor\alpha n\rfloor)$. Thus the optimal meeting probability has a limiting curve. Its values for $1<\alpha<4$ remain an open optimization problem. [Dani, Hayes, Moore and Russell, §5](https://arxiv.org/abs/1609.01582)

More generally, interpolate each normalized survival profile linearly between integer days on $[0,A]$ for fixed $A$. These profiles have Lipschitz constant at most one. Choose $K>A+1$. Every point of $[0,A]$ lies asymptotically within $1/m$ of a coarse endpoint; the fine and base profiles agree there to error at most $\eta_m(K)+o_N(1)$. Hence each base profile transfers with sup-norm error bounded by $\eta_m(K)+2/m+o_N(1)$. For any continuous functional of profiles, the optimum converges by the same subsequence argument, since all the profiles lie in a common compact set by Arzelà–Ascoli and the functional is uniformly continuous there. Taking the integral recovers convergence of optimal normalized truncated meeting time at any fixed normalized horizon.

### Finite-template characterization

A template specifies $m$, horizon $H$, a common law on finite words, and, for each word, a designation of its used labels as anchors or scanned groups. The template may specify the designations directly. Perform the same dilation. Define a continuous normalized survival function for each pair of words by using $D_m$ at block boundaries and, $u\in[0,1]$ of the way through a block, replacing any newly tested mixed group count or newly tested rare-pair count by its preceding count plus $u$. A repeated test or two anchors leave all counts unchanged. The same exact count argument, now at partial blocks, and bounded convergence give the limiting survival averaged over the word pair, denoted $S_{\mathcal T}(t)$. With uniform visits after the final block, its limiting expected-time coefficient is

```math
J(\mathcal T)=\int_0^{H/m}S_{\mathcal T}(t)\,dt+S_{\mathcal T}(H/m).
```

Every such template gives $c\le J(\mathcal T)$. Conversely, the expected-time proof constructs templates with $J(\mathcal T)$ arbitrarily close to $c$; hence $c=\inf_{\mathcal T}J(\mathcal T)$. The law may even be restricted to rational weights, since, for a fixed finite template, its cost depends continuously and quadratically on the word probabilities. One may also allow different private types carrying the same word and different designations. All particular template costs are integrals of piecewise elementary expressions. The companion estimate bounds the finite-size deviation $(c-M_n/n)_+$ explicitly. [One-sided finite-size estimate](finite-size-rate.md)
