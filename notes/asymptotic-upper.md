# A smaller asymptotic upper bound

The largest explicit strategy in Donglei Du's preprint uses 223 components and has limiting cost per café between 0.828459808205237729670730180472 and 0.828459808205237729670730180473. We transfer probability $29/10000$ from one of those components to a new one. The resulting symmetric strategy gives
```math
\limsup_{n\to\infty} M_n/n < 0.828459777823.
```
The gain is about $3.04\times10^{-8}$ in the coefficient. The dilation theorem establishes a common limit. Du's lower bound of 0.811543515639636 applies to it, and a further 220-component strategy gives an upper bound of 0.828454765683554. The exact value remains open. [Du, Theorems 1.1 and 4.2](https://arxiv.org/html/2612.11388v1#S4) · [Original data release](https://github.com/Duke1968/mozart-cafe-verification/releases/tag/v1.0.0) · [Continuity across sizes](size-continuity.md) · [Dilation proof](asymptotic-limit.md) · [220-component strategy](asymptotic-strategy.md)

## The strategy and its verification

Each component follows Du's period of 192 slots and 63 epochs, with fresh uniform choices on subsequent visits. A slot waits at one of three private sites or scans one of 32 groups. During the epochs a player waits or tours according to its private component and its own earlier decisions. The new component changes the slot actions and the subsequent waiting decisions. It uses the same model and the same sufficient statistics for the limiting cost as the published components. Its complete word, rational coin probabilities, waiting-site indices, and the component donating its mass are recorded in the [strategy change](../certificates/asymptotic-component.json).

Write $K(i,j)$ for the limiting normalized mean when the players' components are $i,j$, and $p$ for the published distribution. If $i$ is the donor, $j$ the new component and $h=29/10000$, the changed distribution is $p+h(e_j-e_i)$. Its mean is exactly
```math
p^\top Kp+2h\sum_b p_b[K(j,b)-K(i,b)]
+h^2[K(j,j)+K(i,i)-2K(j,i)].
```
A search that changed individual slots, tour group orders and epoch decisions found the component. Only the displayed rational law enters the bound.

The verifier independently implements Du's pair-cost recursion. It enumerates which of 32 groups might contain each of the other player's waiting locations, integrates survival over slots, and then sums expected future costs backward through the epoch decisions. Alternating Taylor bounds enclose $\exp(-1/32)$, and all subsequent operations round outwards to integer multiples of $10^{-30}$. The resulting cost is between 0.828459777822907862937160179951 and 0.828459777822907862937160179956 using the source enclosure. The default check uses the published baseline and recomputes the perturbation. As a cross-check, applying Du’s separately implemented first-hit-distribution evaluator to the same changed component, all 223 source components and the signed update gives the enclosing endpoints 0.828459777822907862937160179953 and 0.828459777822907862937160179955. The full check also evaluates the original baseline from every pair of schedules and obtains an independent upper endpoint of 0.828459777822907862937160180025. [Independent verifier](../certificates/verify_asymptotic.py) · [Du's limiting kernel and proof](https://arxiv.org/html/2612.11388v1#S4)

The [compressed source table](../certificates/du-asymptotic-law.json.gz) contains Du's original numeric schedules, from `anc/proof/anc/asym_upper/best_law.json` in the v1.0.0 archive. The verifier checks the SHA-256 of its decompressed bytes. [Upstream release](https://github.com/Duke1968/mozart-cafe-verification/releases/tag/v1.0.0)
