# Integer certificates for Weber's three-location theorem

**An integer certificate exists at horizon six.** The supplied matrix achieves Weber's exact truncated value $\omega_6=22/9$. Weber proved the value at every horizon using rational matrices and reported finding integer matrices through $k=5$. The question in his §3 concerns integrality of the certificate. [Weber, §3](https://www.statslab.cam.ac.uk/~rrw1/research/K3%20revised.pdf#page=10) · [Published paper](https://doi.org/10.1287/moor.1110.0528)

## Exact feasibility test

Use Weber's translation-invariant class on $G=(\mathbb Z/3)^k$. An integer first row $x(u)$ defines the full matrix by $X(i,j)=x(j-i)$. Let $m(u)$ be one plus the length of the initial segment of $u$ containing no digit 2. This is the first row of Weber's $M_k$ by its recursion (3). The cap condition is $0\le x(u)\le m(u)$, and every row sum must be $S=3^k\omega_k$.

For each nonzero pair $`\{u,-u\}`$ choose the representative whose first nonzero digit is 1 and store $y_u=x(u)+x(-u)$. Write $a=x(0)$. The integer constraints are
```math
0\le a\le k+1,\qquad 0\le y_u\le m(u)+m(-u),\qquad a+\sum_u y_u=S.
```
Given these bounds the individual entries are recovered by $`x(u)=\min\{m(u),y_u\}`$ and $x(-u)=y_u-x(u)$. For each nonzero frequency $h$ up to sign, require
```math
3\left(a+\sum_{h\cdot u=0\pmod 3}y_u\right)\ \ge\ S.
```
Indeed the eigenvalue of $(X+X^\top)/2$ at frequency $h$ is the real part of $\sum_u x(u)\exp(2\pi i h\cdot u/3)$. The real factor is 1 on the hyperplane and $-1/2$ outside. The displayed inequalities are therefore exactly positive semidefiniteness. The zero frequency has eigenvalue $S$. Together with the row sum this gives $p^\top Xp\ge S/3^k=\omega_k$ for every probability vector $p$, with equality at the uniform distribution.

This integer linear system is necessary and sufficient in the translation-invariant class. A solution is a certificate for Weber's original matrix problem. Infeasibility in this class alone would leave open other integer matrices, since averaging translations can introduce fractions.

## Reducing the horizon-six search

For $k=2b$, consider the following family of optimal policies in Weber's common-clockwise model. At each two-visit block, choose a uniform $s\in\mathbb Z/3$ independently and visit displacements $f+s,f-s$ from the initial home. Each block's $f$ can be any agreed function of the player's previously drawn symbols. Starting from distinct homes, surviving a block is equivalent to the two current symbols coinciding, conditional on equal previous symbols. Indeed the two anchors then have the same offset from their distinct homes. Different symbols yield a meeting on exactly one of the two visits. The first-visit survival probability in a reached block is $2/3$ and the full-block survival probability is $1/3$. Hence all these laws achieve Weber's truncated mean.

For any such optimal law $p$, equality of $p^\top M_kp$ and $p^\top Xp$ forces $x(u)=m(u)$ on the differences of support elements. In particular $a=m(0)=k+1$. All differences whose *first nonzero two-digit block* is $(1,2)$ or $(2,1)$ can occur. Choose equal symbols until that block, and choose different symbols there. Later the two histories differ, so $f$ can be assigned separately at both histories. The later pairs of differences are arbitrary because $(\Delta f,\Delta s)\mapsto(\Delta f+\Delta s,\Delta f-\Delta s)$ is invertible modulo 3.

Likewise equality in the positive semidefinite bound forces every nontrivial frequency having a nonzero Fourier coefficient of an optimal $p$ to have eigenvalue zero. This applies to frequencies whose *last nonzero two-digit block* is $(c,c)$ with $c\ne0$. In that block the contribution to the dot product is $2cf$, independent of its current random symbol. Choose $f$ as a function of the earlier symbol history to cancel the earlier dot product. The frequency is then constant on the support and has a nonzero coefficient.

At $k=6$ there are 364 nonzero pairs up to sign. The first-block rule fixes 91 pair weights at their caps, and the last-block rule sets 91 hyperplane inequalities to equality. A finite integer search supplied the vector below. The verification uses only the cap bounds, prescribed total and Fourier inequalities, so it is independent of how the vector was found. Weber's own recursion has $\alpha_6=25/9$ and gives a different, rational certificate.

## Verification

Run `python3 certificates/verify_weber_integer.py` from the repository root. The horizon-six vector is listed in lexicographic order of the representatives. Its recovered first row has sum $1782$ and the minimum doubled Fourier eigenvalue is zero. This gives an integer $729\times729$ matrix. [Pair weights at horizon six](../certificates/weber-integer-6.txt) · [Exact verifier](../certificates/verify_weber_integer.py)

A 55-second feasibility search at horizon seven returned neither a witness nor a proof of infeasibility. Existence at every horizon remains open in the sources examined.
