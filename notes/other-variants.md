# Other finite-café versions of Alpern's questions

Problems 7–10 in Alpern's survey are research directions across many search spaces. Here are explicit finite-café versions and what we can prove in them. Each statement specifies the success rule or payoff, since these choices change the game. [Alpern, pp. 227–228](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=5)

## More than two players

Suppose $`k`$ independent players use the same private strategy on $n$ anonymous cafés. For the first **pair** to meet, put $`p=1-(n)_k/n^k`$, with $`(n)_k=0`$ when $`k>n`$. Before stopping, pre-sample each no-contact schedule. At each fixed date the $`k`$ physical positions are independent uniform cafés by symmetry. The probability of any collision on that date is $`p`$. The union bound and uniform daily resampling therefore give
```math
\sum_{j\ge0}(1-jp)_+ \ \le\ \inf\mathbb E T_{\rm pair}\ \le\ 1/p .
```
In particular $k>n$ gives exact value one. If $p\to1$, the lower bound from the first two terms and the upper bound give $1+(1-p)+O((1-p)^2)$. For three players at two cafés a pair always meets on day one. A simultaneous meeting of **all** three is different: it has probability $1/4$ that day. Uniform daily visits give mean $n^{k-1}$ for a simultaneous all-player meeting. Whether players who have already met exchange information or stick together is a separate model. The general optimal means remain open here.

## Different starting times

Fix an unknown nonnegative integer offset. Minimize the worst expected number of visits counted from the later arrival. Players follow the same private law from their own first visits and see no common start signal. The offset zero is allowed, giving lower bound $M_n$. Uniform independent choices daily meet with probability $1/n$ regardless of the offset, giving upper bound $n$. Thus the minimax value is exactly **2** at two cafés. The bounds leave the value at larger sizes unresolved.

## Success without occupying the same café

For an anonymous partition into $m$ equal groups, suppose being anywhere in the **same group** counts as success. The value is exactly $M_m$: project every path to its groups, or lift any group strategy by choosing a café within the chosen group. An independent private labeling within each group is enough for the lift. If instead the objective is to reach **different groups**, the exact value is $m/(m-1)$ for $m\ge2$. Pre-sample the two complete group paths. In common physical coordinates they have the same law and are independent, since private labelings are independent once group names are fixed by the analyst. Failure through day $t$ requires that their entire group prefixes agree. For prefix probabilities $p_w$ it has probability $\sum_w p_w^2\ge m^{-t}$. Uniform resampling attains this bound at every deadline. These are two solved choices of Alpern's proposed success relation on pairs of positions. Other relations may distinguish more than the groups.

## When should the players give up?

For a concrete version of Problem 10, condition on one's own presence. The other person is absent with prior probability $a$. Value a meeting at $B$, pay $c>0$ for each visit actually made, and give both players the same deterministic deadline $k$ before play starts. With uniform daily visits let $s=1-1/n$. Increasing $k$ to $k+1$ changes the expected net payoff by
```math
B(1-a)s^k/n-c\{a+(1-a)s^k\}.
```
Thus visits are worthwhile as long as the posterior probability of presence, $(1-a)s^k/[a+(1-a)s^k]$, times $B/n$ exceeds the visit cost. Ties may be taken either way. This gives the exact optimal deadline in this class, including immediate stopping or no finite cutoff.

At two cafés the result optimizes over **all movement laws with a common predetermined deadline**. In common physical coordinates the binary prefix probabilities satisfy $p_{\bar w}=p_w$ by uniform private relabeling. Failure of a present pair for $t$ visits requires complementary prefixes, so its probability is $\sum_w p_w p_{\bar w}=\sum_w p_w^2\ge2^{-t}$. Uniform visits simultaneously maximize success at the deadline and minimize expected visit costs through the deadline. History-dependent stopping, different costs and general $n$ remain distinct optimization questions. [Alpern's proposed payoffs and absence models](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=6)
