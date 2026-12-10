# A one-sided estimate for the finite-size coefficient

Let $c=\lim_{N\to\infty}M_N/N$. The [dilation proof](asymptotic-limit.md) yields the following effective inequality. For every $n\ge16$ and integer $1\le K\le \sqrt n$,

```math
c\;\le\;\frac{M_n}{n}+e^{1-K}+26(K+1)K^{2/3}n^{-1/3}.
\tag{1}
```

In particular $(c-M_n/n)_+=O(n^{-1/3}(\log n)^{5/3})$. The estimate controls approach from below. The constants give informative numerical bounds only at large catalogue sizes.

### Quantitative sparse avoidance

Let $\pi$ be a uniform bijection between $r\ge2$ columns and rows. Suppose a set $Z$ contains $z$ forbidden pairs with maximum row and column degree $d$. If $W$ counts hits, then

$$
\left|\Pr(W=0)-e^{-z/r}\right|\le \frac1r+\frac{2d}r+\frac{z}{r(r-1)}.
\tag{2}
$$

For $z=0$ this is immediate. Otherwise take $\lambda=z/r$ and select a uniform forbidden edge $(a,b)$ independently of $\pi$. Swap the images of columns $b$ and $\pi^{-1}(a)$ to force $b\mapsto a$, and let $W^s$ count hits after the swap. The resulting permutation, conditional on the chosen edge, is uniform among those containing it, as all such permutations have $r$ equiprobable preimages. Summing over edges gives $\mathbb E[Wg(W)]=\lambda\mathbb E g(W^s)$ for any $g$.

If $\pi(b)=a$, an event of probability $1/r$, then $W+1-W^s=1$. Otherwise write $u=\pi(b)$ and $v=\pi^{-1}(a)$. Besides the forced edge, the swap removes the possible hits $(u,b)$ and $(a,v)$, and creates the possible hit $(u,v)$. The two removed hit probabilities are individually at most $d/r$. For fixed $u\ne a,v\ne b$, the event of the two corresponding assignments has probability $1/[r(r-1)]$. Thus the new, unforced hit has probability at most $z/[r(r-1)]$. This bounds $\mathbb E|W+1-W^s|$ by the right side of (2).

For completeness, let $f(0)=0$ and $`f(k)=\int_0^1t^{k-1}e^{-\lambda t}\,dt`$ for $k\ge1$. Integration by parts gives $`\lambda f(k+1)-kf(k)=\mathbf1_{\{k=0\}}-e^{-\lambda}`$. On the positive integers $f$ decreases from $(1-e^{-\lambda})/\lambda$ to zero. Since $W+1,W^s\ge1$, the size-bias identity implies

$$
\left|\Pr(W=0)-e^{-\lambda}\right|
=\lambda\left|\mathbb E[f(W+1)-f(W^s)]\right|
\le\mathbb E|W+1-W^s|.
$$

This proves (2).

### Uniform error for a base horizon of $Kn$ visits

For any pair of private words of length $Kn$, classify each label occurring more than $s=K^{2/3}n^{2/3}$ times as frequent. This horizon-dependent threshold balances the error from frequent-partner collisions with the maximum degree of a rare label. If $a,b$ are the two counts of frequent labels, $a,b\le Kn/s=K^{1/3}n^{1/3}$. Put $u=s/n=K^{2/3}n^{-1/3}\le1$. At every prefix, the error between its actual survival and Du's distinct-test expression $D_n$ is at most

$$
\eta_n(K)=26u=26K^{2/3}n^{-1/3}.
\tag{3}
$$

Here are the constants, keeping the dependence on $K$ explicit. Conditioning on the absence of every frequent–frequent match changes any probability by at most $ab/n\le u$. Under this condition the ordered lists of partners of frequent labels are independent uniform injections into the opposite rare labels. All pairs of such injections have the same number of completions. Their law is the independent uniform partner model on all $n$ labels conditioned on no forbidden frequent partners and no same-list collisions. The probability of violating that conditioning in the independent model is at most

$$
\frac{2ab}n+\frac{a(a-1)+b(b-1)}{2n}\le 3u.
$$

Thus the conditional probability of avoiding the mixed tests differs from the product of Du's mixed-avoidance factors by at most this amount. The remaining bijection has size $r=n-a-b\ge n/2$ because $a,b\le\sqrt n$ and $n\ge16$. The surviving rare–rare forbidden set has $z'\le z\le Kn$ edges and degree at most $s$. Conditional on each exposure, (2) bounds its sparse-avoidance error by $2/n+4u+8K/n\le14u$, since $r-1\ge n/4$.

The expected number of deleted rare–rare edges is at most $z[b/(n-a)+a/(n-b)]$, by uniformity of the partner lists. Consequently

$$
\mathbb E|z'/r-z/n|
\le \mathbb E(z-z')/n+z(a+b)/(nr)
\le 4K(a+b)/n\le 8K^{4/3}n^{-2/3}=8u^2\le 8u.
$$

The exponential on the negative half line has Lipschitz constant one. Multiplying by the mixed-avoidance indicator before averaging only reduces the absolute error. Summing the preceding bounds and using $K\ge1$ proves (3), with the constant 26. The argument quantitatively refines the exposure calculation in [Du, Lemma 2.2](https://arxiv.org/html/2612.11388v1#S2).

### A uniform bound on surviving a truncation

Put $H=Kn$. Choose a private prefix law attaining $L=\inf\mathbb E\min(\tau_n,H+1)$. The finite simplex is compact and the payoff is quadratic, so a minimizer exists. For this law, let $S_j=\Pr(\tau_n>j)$ for $0\le j\le H$ and $U_j=\sum_{k=j}^H S_k$. At any deterministic cut $j$, both players can replace their suffix by independent uniform visits. Conditional on the preceding failures and even on the relative permutation, this has mean additional time $n$. Hence the optimality of the chosen prefix implies $U_j\le nS_j$. Otherwise the replacement would strictly improve the truncated cost. Together with $U_0=L\le M_n\le n$, this gives

$$
U_{j+1}=U_j-S_j\le(1-1/n)U_j,
\qquad
S_H\le U_{H-n+1}/n\le(1-1/n)^{H-n+1}\le e^{1-K}.
$$

Dilate this minimizing prefix using the threshold $s$ on the base word. For fixed $n,K$ and sufficiently large $N$, its frequent anchors and scanned clones still meet the standard $N^{2/3}$ fine-size classification. Switch to independent uniform visits after the dilation. In the limit $N\to\infty$ the blockwise upper sum in the dilation theorem gives

$$
c\le n^{-1}\sum_{j=0}^{H-1} S_j+S_H+(K+1)\eta_n(K).
$$

The sum divided by $n$ is at most $L/n\le M_n/n$. Inserting (3) and the survival bound proves (1). Taking $K=\lceil\log n\rceil$ for sufficiently large $n$ gives the stated asymptotic rate.
