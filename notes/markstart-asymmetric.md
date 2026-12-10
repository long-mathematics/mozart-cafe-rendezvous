# The asymmetric marked-start threshold is five

Baston and Gal ask for the least $n$ at which wait-for-mummy is suboptimal on the complete graph with recognizable starting marks. That number is **five**. Their clock starts at time zero with two independent uniform sites. The players can agree on distinct roles and can recognize the other player's starting site when they visit it. Wait-for-mummy, in which one player stays home and the other searches, has mean $(n-1)/2$. The authors give optimality for $n=2,3$ and an asymptotic improvement for large $n$. [Baston and Gal, §3, pp. 726–727](https://doi.org/10.1002/nav.1044) · [Full text](https://www.academia.edu/17344267/Rendezvous_search_when_marks_are_left_at_the_starting_points)

**An improving strategy for every $n\ge5$.** After an initial miss both players move at time one to a uniformly chosen site different from their own home. If they miss again, A returns home permanently. B visits A's home at time two if B just found its mark. Otherwise B searches the $n-2$ sites B has yet to visit in a private random order. Conditional on distinct starts, B finds A's mark at time one with probability $1/(n-1)$. The players meet at time one with probability $(n-2)/(n-1)^2$, since both moves must select the same site outside the two homes. These events are disjoint. In the remaining event, of probability $(n-2)^2/(n-1)^2$, B finds A in a mean of $(n-1)/2$ additional visits. Thus the unconditional mean is

$$
\frac{n-1}{n}\left[1+\frac{1}{n-1}
+\frac{(n-2)^2}{(n-1)^2}\frac{n-1}{2}\right]
=\frac{n^2-2n+4}{2n}.
$$

The saving is $(n-4)/(2n)$, giving $19/10$ in place of $2$ at five sites.

**Optimality at four sites.** Give each player private labels $0,1,2,3$ with 0 at home, and let $\pi$ carry B's labels to A's. Conditional on distinct starts there are 18 equiprobable permutations with $\pi(0)\ne0$. Fix the private random seeds, so that each player has a deterministic rule. Independent renaming of each player's three non-home labels makes the first move either 0 or 1. At the second visit each player knows their first move, the failure to meet, and whether that first move found the mark. Thus a pair of second-visit rules is completely described by four labels, the two possible responses for each player. The counts below minimize over all such responses.

| First move of A | First move of B | Survive time one | Minimum surviving time two |
| --- | --- | ---: | ---: |
| Wait | Wait | 18 | 12 |
| Wait | Move | 12 | 6 |
| Move | Wait | 12 | 6 |
| Move | Move | 14 | 4 |

For a direct calculation with first moves $i,j$, keep the permutations with $\pi(j)\ne i$. Give A labels $a_0,a_1$ to use on failure or success in finding the mark, and B labels $b_0,b_1$. Count surviving permutations for which $a_{[\pi(0)=i]}\ne\pi(b_{[\pi(j)=0]})$, taking the minimum over the $4^4$ label choices. This gives the last column. The procedure allows each player to use every inference their observations support. A randomized policy averages deterministic costs, so the same lower bound applies to arbitrary private randomization.

For every row, 18 plus the last two counts is at least 36. Conditional on distinct starts this gives $\mathbb E[\min(T,3)]\ge36/18=2$ by summing the survival probabilities at times 0, 1 and 2. Multiplying by $3/4$ gives the unconditional lower bound $3/2$. Wait-for-mummy attains it. [Exact enumeration](../certificates/verify_markstart_asymmetric.py)
