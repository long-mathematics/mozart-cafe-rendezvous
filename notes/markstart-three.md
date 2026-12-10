# Three cafés with marks at the starting vertices

**Theorem.** The mixed symmetric markstart value on $K_3$ is $7/6$ when an initial meeting counts as time zero. Conditional on distinct initial homes, the minimum expected additional time is $7/4$. Baston and Gal gave the attaining pure policy in 2001 and conjectured that independent mixing could not improve it. The lower bound below covers arbitrary private randomization, information from marks, and revisits to all vertices. [Baston and Gal, §3](https://doi.org/10.1002/nav.1044)

The two initial homes are independent and uniform. A mark stays at each home, and a player sees the mark at the vertex they visit. A meeting occurs when the two players occupy the same vertex at the same integer time. After a time-zero failure, call the three vertices one's own home, the other home, and the unmarked café. Visiting either non-home vertex once identifies all three. The players have independent private orders for their two non-home vertices.

**The attaining policy.** Move to a non-home café at time one. Both independently choose the unmarked café with probability $1/4$, giving an immediate meeting. At time two both can go to the unmarked café. Conditional on distinct homes this gives mean $1/4+2(3/4)=7/4$.

**The lower bound.** Let $T$ be the additional meeting time given distinct homes. Pre-sample each player's private random choices for the first two visits, including contingencies for both possible observations. After a first-step wait, the second action on a failure is to wait again or move to a non-home vertex. After a first-step move, there are three choices at time two for each of the two possible mark observations. This gives $2+3^2=11$ deterministic policies up to private renaming. Conditional on such a policy, the first chosen non-home vertex (whenever required) is uniform among the player's two physical alternatives. The private orientations are independent. In particular this reduction allows the second action to depend on the first-step observation and on failure to meet.

Assign a number $v(P)$ to each policy. It is $+1$ for a player who waits twice, $-1$ for a player who moves first and would visit the other home after initially visiting the unmarked café, and zero otherwise. For every pair of policies $P,Q$ we claim
```math
4\,\mathbb E[\min(T,3)\mid P,Q]\ \ge\ 7+v(P)v(Q).
```

* If both initially wait, they need at least two visits, which suffices for the claimed bound.
* Suppose one waits twice and the other moves first. With probability $1/2$ they meet on the first visit. Otherwise the mover has visited the unmarked café. If the mover has score $-1$, they then meet at time two and the scaled cost is $6$. For a mover of score zero they miss at time two as well and the scaled cost is $8$.
* Suppose one waits and then moves, while the other moves first. They meet at time one with probability $1/2$. Conditional on that meeting failing, the waiter's second choice is uniform on two cafés, independently of the mover's physical choice then. At least $1/4$ of all plays therefore survive both visits. The scaled cost is at least $4(1+1/2+1/4)=7$.
* If both move first, just one of the four equally likely first-visit configurations gives a meeting. This already gives scaled cost at least $7$. If both have score $-1$, at least one of the other three configurations also misses at time two. Indeed, if only one initially visits the unmarked café, that player next visits the other home. To meet in both such configurations, each player's response after visiting a mark must be to go to their own home. When both initially visit a mark they would then return to distinct homes. The resulting lower bound on scaled cost is $4(1+3/4+1/4)=8$.

If $P$ and $Q$ are independent draws from the common law, $\mathbb E[v(P)v(Q)]=(\mathbb E v(P))^2\ge0$. Averaging the pair inequality gives $\mathbb E T\ge\mathbb E\min(T,3)\ge7/4$. An initial meeting has probability $1/3$, giving the unconditional optimum $(2/3)(7/4)=7/6$.

Leonard Pick's 2021 thesis studies related models and describes a token as a commitment never to return. Section 3.2 computes the same $7/4$ conditional mean for the move-first policy with inference. Section 3.1 considers a separate requirement of physically visiting a token to discover it. The lower bound here includes return visits, as allowed in Baston and Gal's §3. [Pick, introduction and Chapters 3–4](https://jscholarship.library.jhu.edu/server/api/core/bitstreams/7fe3fe14-33c1-4f06-9604-4a4f88f76106/content)

Run `python3 certificates/verify_markstart_three.py` from the repository root to check the pair inequality on all 121 ordered policy pairs using integer counts over their four equally probable orientations.
