# Ordering partial tours and a certified asymptotic upper bound

The 220-component strategy below gives

$$
c=\lim_{n\to\infty}M_n/n\le0.828454765683553383617358951248 .
$$

It improves Du's 223-component strategy by at least $0.000005042521684346053371229224$. Du’s two outward-rounded evaluations and the repository’s independent implementation gave the same interval $`[0.828454765683553383617358951247,\;0.828454765683553383617358951248]`$. These endpoints enclose the cost of this particular law. An earlier repository certificate gave $c<0.828459777823$. The unrestricted lower bound used here is Du's $0.811543515639636275397644040430$. [Du, §§4–5](https://arxiv.org/html/2612.11388v1#S4) · [Existence of the unrestricted limit](asymptotic-limit.md) · [Earlier repository certificate](asymptotic-upper.md)

## What to scan first after a failure

A player in Du's strategy holds three private waiting sites and partitions the rest of the catalogue into $h=32$ private groups. After a prefix of partial scans and waits, a player can make up to 63 complete tours or waits according to a private decision tree. A mixed epoch meets with certainty, since the tour visits every café. Thus two players who reach a new epoch have had the same tail roles at every previous epoch. In the limiting cost formula, a simultaneous tour contributes survival factor $z=e^{-1}$, independently of which remaining group contains the other player's waiting site. A simultaneous wait also preserves the relative probabilities of those groups. [Du, Lemma 4.1](https://arxiv.org/html/2612.11388v1#S4)

**Ordering rule.** Fix the component law, prefixes, tail coins and waiting sites. At nodes where a component must use a common complete-tour order, place the groups in decreasing order of their total probability mass as the target of a mixed tour, weighted by the probability of actually reaching each node and taking that role. For differing scan durations $d_g$, use mass divided by $d_g$ when those masses, within-group mean hit times and later reach probabilities are independent of the order.

To derive the masses, fix touring component $i$. Let $p_j$ be the probability of opponent component $j$, $U_{ij}$ the prefix survival, and $L_{ij,a}$ the groups of player $i$ still possible for waiting site $a$ of player $j$. Write $u_{ik}$ for the wait probability of component $i$ at node $k$, and $a_{jk}$ for component $j$'s waiting site there. Conditional on the component pair, start the root with reach multiplier one. At a joint-wait child multiply by $u_{ik}u_{jk}$. At a joint-tour child multiply by $z(1-u_{ik})(1-u_{jk})$. Denote the resulting multiplier by $R_{ijk}$. For a node reused for $B$ terminal epochs, multiply its entrance weight by $\sum_{t=0}^{B-1}[u_{ik}u_{jk}+z(1-u_{ik})(1-u_{jk})]^t$ to count all possible visits. The published tree has 58 epochs at a reused node.

For a collection $S$ of nodes sharing one order, form

```math
b_i(g)=\sum_{k\in S}\sum_j p_j R_{ijk}U_{ij}(1-u_{ik})u_{jk}
\frac{\mathbf1\{g\in L_{ij,a_{jk}}\}}{|L_{ij,a_{jk}}|},
```

taking a term with an empty candidate set as zero. This sum averages over the other player's hidden component. Conditional on a possible group, the target's position is uniform. For equal-sized groups the order-dependent part of the symmetric cost from these nodes is therefore

```math
\frac{2}{h}\sum_i p_i\sum_g b_i(g)(\mathop{\mathrm{rank}}\nolimits_i(g)-1/2).
```

The factor two counts the two orientations of a mixed tour. For groups $g,h'$ of durations $d_g,d_{h'}$, putting $g$ first instead of $h'$ changes expected cost by $b_i(h')d_g-b_i(g)d_{h'}$. Interchanging adjacent out-of-order groups proves the rule. A tour shared across the whole tree can be implemented by renaming the groups throughout the component's prefix while keeping the canonical tour order.

As a short certificate, take component 144 in the original JSON insertion order, whose integer mass is $14050364693228752$. Exchange group labels 14 and 26 in all of its prefix slots. This single edit reduces the mixture's coefficient by between $0.000000008406416539245544729598$ and $0.000000008406416539245544729599$. Only pairs containing the edited component contribute to the difference. The 220-component strategy achieves its larger improvement by also modifying prefix slots, adding candidate components and optimizing their weights.

## Reproduction

From the repository root, run the first command to evaluate the patched law with the bundled data and the repository’s own pair-cost implementation. To reproduce the 30-decimal enclosure and the single-swap calculation, download the full ZIP from Du's v1.0.0 release and run the following two commands. These checks use Python 3.10 or later and its standard library. [Original verification release](https://github.com/Duke1968/mozart-cafe-verification/releases/tag/v1.0.0)

```sh
python certificates/verify_asymptotic_220.py
python certificates/verify_asymptotic_220.py Mozart_Cafe_arXiv_Submission_Full.zip --swap
python certificates/verify_asymptotic_220.py Mozart_Cafe_arXiv_Submission_Full.zip --double
```

The checker verifies the SHA-256 digests of the original strategy and the two-auditor Python module. Each row of the patch selects a one-based source component, gives a new integer mass and lists the changed prefix slots. Each edit consists of a two-digit hexadecimal zero-based slot index followed by the new symbol. A row inherits its source component's tail parameters. The 220 resulting masses sum to $10000000000000003$. Both players sample independently from these normalized weights. The primary auditor uses candidate sets and rank moments. The independent auditor reconstructs first-hit distributions and iterates the tail epochs. Both use directed integer arithmetic and rigorous exponential bounds. [Patch](../certificates/asymptotic_patch.json) · [Checker](../certificates/verify_asymptotic_220.py)
