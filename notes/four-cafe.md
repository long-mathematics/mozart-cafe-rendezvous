# Four-café strategies and a strict value of bank information

The ordinary model allows each player to choose any café each day. The two players share a clock and a strategy, have no shared randomness, and meet when they choose the same physical café on the same day. In the river model the four cafés come in two recognizable pairs, one on each bank. Neither bank nor any café has a common name. The players learn only their own visits and whether they met. [Alpern, Problems 5 and 6](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=4)

## Counting one block

Each row of a certificate contains a visit word and a positive integer weight. Each player independently samples one word with probability proportional to its weight and follows it in a private labeling. For each ordered word pair and each possible relative labeling, compare the two physical visits in order. If the first meeting is at visit $j$, its block cost is $j$. If an entire block of length $h$ fails, its block cost is $h$ and it contributes one failure.

Let $q$ be the total weight and $g$ the number of equiprobable relative labelings. Give a pair of words of weights $u,v$ mass $uv$ at every labeling. Let $A$ be the summed block cost, $B$ the failed mass and $N=gq^2$ the total mass. If after failure the players independently renew so that the next block has the same law, the expected number of visits $E$ satisfies $E=A/N+(B/N)E$. Thus $E=A/(N-B)$. The renewal rules below specify which private labels the players redraw.

## Four ordinary cafés

The first day's cafés are chosen uniformly. If the players miss, their original cafés remain their respective homes. At the start of each 18-visit block each gives the three non-home cafés a fresh private uniform labeling, keeps label 0 at home, and independently samples a new word. For any fixed distinct physical homes, there are 18 equiprobable relative labelings, precisely the permutations with $\pi(0)\ne0$. This conditional distribution is the same after every failed block because new private labels and words are drawn. The expected meeting day is $1+3E/4$. [Du, §§8 and 12](https://arxiv.org/html/2612.11388v1#S12)

The previous repository law refined the 1,191 schedules in Du's December 2026 release. Starting from that refinement, we canonicalized the non-home labels, evaluated individual visit changes against the current mixture, added promising schedules, and transferred probability mass between them. The final rational law has 1,186 distinct 18-visit words. Its expected meeting day follows by integer enumeration. [Previous repository law](https://github.com/long-mathematics/mozart-cafe-rendezvous/blob/f9d2dee/certificates/four-cafe.csv) · [Du's source data, v1.0.0](https://github.com/Duke1968/mozart-cafe-verification/releases/tag/v1.0.0)

| Certificate | $q$ | $A$ | $B$ | $N$ |
| --- | ---: | ---: | ---: | ---: |
| [18 visits, 1,186 words](../certificates/four-cafe.csv) | 10,000,000 | 6,138,781,806,402,613 | 2,196,395,917,005 | 1,800,000,000,000,000 |
| [15 visits, 224 words](../certificates/four-cafe-256.csv) | 256 | 4,013,450 | 4,707 | 1,179,648 |

The first row and Du's unrestricted lower bound give

$$
\frac{16896096227663227}{4800000000000000}
\ \le\ M_4\ \le\ \frac{8535853278513273}{2397071472110660}
\ <\ 3.560950675784.
$$

The new law saves 0.001176956775 days against Du's upper endpoint and 0.001136182852 against the previous repository law. The certified gap is about 0.040930628353 days. [Published interval](https://arxiv.org/html/2612.11388v1#S1) · [Integer verifier](../certificates/verify.py)

The second row provides a smaller strategy. Eight independent fair bits per player suffice to select a word at the beginning of each block, in addition to the private random labeling. Partition the 256 possible outcomes into intervals of the listed integer weights. Its exact expected meeting day is $2790019/783294<3.561906$, which also improves the previous repository endpoint. We obtained it by shortening the horizon, rounding to 256 slots, and exchanging individual slots between words.

## Two cafés on each bank

**Proposition.** Knowing the two unlabeled banks strictly decreases the optimal expected meeting day for four cafés.

Use 12-day blocks starting on day one. At the start of *every* block a player uniformly chooses a private café 0, calls its bankmate 1, and flips a fair coin to name the other bank's two cafés 2 and 3. Each independently chooses a schedule and follows it. These eight equally likely private labelings give eight equally likely relative permutations. A player makes fresh choices of all labels, including café 0, after every failure. Thus $A/(N-B)$ is the unconditional expected meeting day. No correction for an initial miss is needed.

For a short certificate each player chooses uniformly among [80 schedules](../certificates/river-simple.csv). The $8\cdot80^2=51{,}200$ equally likely combinations have total block cost 178,284. Exactly 534 combinations fail. This gives

```math
M_{2+2}^{\rm river}\le \frac{178284}{51200-534}
 =\frac{89142}{25333}<3.519<3.520\lt M_4.
```

The last strict inequality follows from Du's ordinary-game lower certificate. It applies to arbitrary private memory and randomization. This proves the four-café instance of Alpern's comparison. [Alpern, Problem 6](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=4) · [Du, Theorem 1.2](https://arxiv.org/html/2612.11388v1#S1)

A separate [weighted strategy on 150 schedules](../certificates/four-cafe-river.csv) has $q=9{,}999{,}936$, $A=2{,}784{,}012{,}502{,}862{,}205$, $B=7{,}662{,}297{,}070{,}910$ and $N=799{,}989{,}760{,}032{,}768$. Its mean is $2784012502862205/792327462961858<3.513715$. This certifies a saving of more than 0.006305 days relative to the **best possible** ordinary strategy. The exact river value is open.

The river search began with randomly generated schedules. It varied the visits and their integer sampling weights to reduce the renewal cost. The uniform certificate uses a subset chosen for its performance under equal weights. Both conclusions follow by exact enumeration of the deposited schedules. The project's checker recomputes all four finite upper certificates. The unrestricted ordinary lower bound is taken from Du's preprint.
