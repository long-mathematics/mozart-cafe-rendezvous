# Exact deadline bounds for stationary reversible caches

Suppose each player runs an independent copy of the same finite stationary reversible Markov chain. A function of its hidden state specifies a private cache of $k$ distinct labels. Each player's uniform private labeling is drawn once and kept fixed. A meeting occurs on the first day the physical caches overlap. This includes the $k$ resident items of a stationary reversible ordered cache such as CLIMB. The one-slot result and its connection to detailed balance are proved in the [single-location caching note](caching.md).

If $2k>n$, meeting is certain on day one. Assume $1\le k\le n/2$. Write $v=\binom nk$, $d_j=\binom kj\binom{n-k}{j}$, and $q=d_k/v$. Here $q$ is the first-day failure probability. Let $w_j$ be the probability that a player replaces exactly $j$ of its cached items in a single transition. Set

$$
L_\ell=\sum_{j=0}^k \frac{w_j}{d_j}
\binom{\ell}{k-j}\binom{n-k-\ell}{j},
\qquad
\beta(w)=\frac1{d_k}\sum_{\ell=0}^k d_\ell L_\ell^2,
$$

with impossible binomial coefficients equal to zero.

**Theorem.** At prescribed $w$, the minimum probability of remaining disjoint through day $t\ge1$ is $q\beta(w)^{t-1}$. One stationary reversible chain attains it at every deadline. Start with a uniform cache. On every transition draw $j$ from $w$, then choose uniformly from the $d_j$ caches that differ from the present cache in exactly $j$ items. The minimum mean is $1+q/(1-\beta(w))$, interpreted as infinite when $\beta(w)=1$.

**Proof.** Let $A,B$ range over $k$-sets and put $\ell(A,B)=k-|A\cap B|$. For one player the two-day physical cache law, after averaging its fixed private labeling, is $P_{AB}/v$ where $P_{AB}=w_{\ell(A,B)}/d_{\ell(A,B)}$. Uniform relabeling makes every ordered pair with a given $\ell$ equiprobable. This describes two observations even when the observed process has hidden memory. Write $D_{AB}=\mathbf1_{A\cap B=\varnothing}$. Both $D$ and $P$ are symmetric. Their product is invariant under simultaneous permutations of all labels. Every ordered pair $(A,B)$ can be exchanged with $(B,A)$ by such a permutation, so $DP$ is symmetric. Equivalently $DP=PD$. For $\ell(A,B)=\ell$, the entry $`(DP)_{AB}`$ equals $`L_\ell`$. To count intermediate sets disjoint from $A$ at distance $j$ from $B$, choose $k-j$ elements from $B\setminus A$ and $j$ outside $A\cup B$.

Independence of the two players gives the probability of disjointness on both days as

```math
v^{-2}\mathop{\mathrm{tr}}\nolimits(DPDP)
=v^{-2}\sum_{A,B}(DP)_{AB}^2
=q\beta(w).
```

Augment the pair of hidden chains with their two frozen labelings. This joint chain is stationary and reversible. Condition its stationary law on disjoint caches and kill every transition that enters an intersecting pair. Under this conditioning the mean one-step survival is $\beta(w)$. The reversible path inequality gives survival through another $t-1$ steps at least $\beta(w)^{t-1}$. For the displayed realizing chain, every disjoint pair has the same conditional probability of remaining disjoint, since relabeling acts transitively on disjoint pairs. The survival bound is therefore exact throughout. Summation gives the mean. [Proof of the reversible path inequality](caching.md#the-optimal-strategy-at-a-prescribed-repeat-probability) · [Blakley and Roy (1965)](https://doi.org/10.1090/S0002-9939-1965-0184950-9)

**Turnover constraints.** Each row of $DP$ sums to $d_k$, so its average entry is $q$. The mean-square bound gives $\beta(w)\ge q$, with equality precisely when $DP=q\mathbf1\mathbf1^\mathsf T$. In fact $D$ is invertible. For a set $T$ of size $j\le k$ let $f_T(A)=\mathbf1_{T\subseteq A}$. Then

$$
Df_T=\binom{n-k-j}{k-j}\sum_{U\subseteq T}(-1)^{|U|}f_U .
$$

The coefficient is nonzero. Induction on $j$ shows each $f_T$ belongs to the image of $D$, including all point masses at $j=k$. Since the uniform kernel $P=\mathbf1\mathbf1^\mathsf T/v$ realizes $DP=q\mathbf1\mathbf1^\mathsf T$, it is the unique one-step kernel achieving $\beta=q$. Thus independent uniform daily caches attain the minimum mean $1/(1-q)$ at free turnover. Under a hard cap of $r<k$ changes, the best reversible mean is strictly larger. Its exact value follows by minimizing the displayed strictly convex quadratic $\beta(w)$ subject to $w_j\ge0$, $\sum_jw_j=1$, and $w_j=0$ for $j>r$. Strict convexity follows from invertibility of $D$ and injectivity of $w\mapsto P$. A constraint on expected turnover is imposed by $\sum_j jw_j\le r$ instead.

When $n=2k$, $D$ is the complement permutation, $q=1/v$, and $\beta(w)=\sum_j w_j^2/d_j$. Under a cap $r$ it has minimum $1/V_r$, with $V_r=\sum_{j=0}^r d_j$, attained at $w_j=d_j/V_r$ for $0\le j\le r$. At four cafés with capacity two and one allowed replacement, $V_1=5$. Staying with probability $1/5$ and otherwise choosing a uniform one-item replacement gives the exact reversible-class mean $29/24$ days. [Exact four-café enumeration](../certificates/verify_caching.py)
