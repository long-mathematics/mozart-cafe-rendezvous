# Geometric convergence of the exact four-café truncations

Let $T$ count additional visits starting from distinct homes in the ordinary game. Write $R=\inf\mathbb{E}T$ and $L_h=\min\mathbb{E}\min(T,h+1)$, where the latter minimum is over common private laws on the first $h$ visits. Thus $L_0=1$. Each minimum exists because the set of distributions on the finite list of visit words is compact and the finite payoff is a continuous quadratic function. The unrestricted meeting-day value is $M_4=1+3R/4$. Du's Theorem 13.1 proves convergence via a restart bound. The following refinement estimates the missing tail by the difference between two consecutive *optimal* truncated values. [Du, §13](https://arxiv.org/html/2612.11388v1#S13)

**Proposition.** For any feasible strategy of finite conditional mean $R_0$ and every $h\ge1$,

$$
0\le R-L_h\le(R_0-1)(L_h-L_{h-1}).
$$

In particular,

$$
0\le R-L_h\le(R_0-1)(1-1/R_0)^h.
$$

**Proof.** Take a minimizing horizon-$`h`$ law and let $b$ be its probability of surviving all $`h`$ visits. Its expected cost capped at $`h`$ is $L_h-b$. Its projection onto the first $h-1$ visits is feasible there, so $L_{h-1}\le L_h-b$. Hence $b\le L_h-L_{h-1}$.

Use the minimizing law for $h$ visits. After a failure, start the feasible strategy from the current distinct cafés with fresh private labels. Uniform relabeling gives the same conditional mean $R_0$ for every distinct pair of physical cafés, whatever the earlier histories. The resulting conditional mean is $L_h-b+bR_0$. This proves the first inequality.

Set $e_h=R-L_h$. The bound gives $e_h\le(R_0-1)(e_{h-1}-e_h)$, so $e_h\le(1-1/R_0)e_{h-1}$. Iterating and using $e_0=R-1\le R_0-1$ gives the geometric bound.

Taking the feasible law in the [18-visit certificate](four-cafe.md#four-ordinary-cafés) yields $R_0=6138781806402613/1797803604082995$ and contraction factor below $0.707141$. These are bounds on the error of *exactly optimized* truncations. Their dimension grows quickly. A trial distribution by itself only gives an upper estimate for a truncated minimum. An exact unrestricted value or a matching infinite-horizon lower certificate remains open.

**Rationality at each finite horizon.** The truncated objective is $x^\top Cx$ for a symmetric rational matrix $C$. On the support $S$ of a minimizer, the stationarity equations are $C_{SS}x_S=c\mathbf1$ and $\mathbf1^\top x_S=1$. These are rational linear equations with a real solution having all support entries positive. Rational solutions are dense in that affine solution space, so a positive rational solution exists. Any two normalized solutions give the same $c$ by evaluating $y_S^\top C_{SS}x_S$ in both orders. This common $c$ is the value at the minimizer. Thus each $L_h$ is rational and could be found by finite support enumeration. The geometric estimate does not imply rationality of its infinite limit.
