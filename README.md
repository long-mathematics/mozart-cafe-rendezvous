# Mozart Café rendezvous

Two players visit one café each day until they meet. They use the same strategy, with independent private randomness, and can recognize places they have visited. In the ordinary game there are no shared names or landmarks. Write $M_n$ for the smallest achievable expected meeting day with $n$ cafés, counting the first visit as day one. If $R_n$ is the infimum of the expected additional visits conditional on distinct first cafés, then $M_n=1+(1-1/n)R_n$. [Original discrete game](https://doi.org/10.2307/3214827) · [Four-café formulation](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=4)

[**Problem register**](PROBLEMS.md) — twelve questions with original sources, status, known cases and precise model assumptions. Last checked 9 December 2026.

## Four cafés

| Model | What is proved |
| --- | --- |
| Four indistinguishable cafés | Du's lower bound and the strategy here give $3.520020047429838 < M_4 < 3.562086858636$. The exact value remains open. [Proof and strategies](notes/four-cafe.md) · [Du, Theorem 1.2](https://arxiv.org/html/2612.11388v1#S1) |
| Two cafés on each of two unnamed riverbanks | The bank partition **strictly reduces the optimal expected time**. A 12-day strategy has exact mean $2784012502862205/792327462961858$, less than 3.513715. Even a uniform choice among 80 schedules beats the ordinary game's lower bound. The exact river value and the result for larger pairs of banks remain open. [Four-café separation](notes/four-cafe.md#two-cafés-on-each-bank) · [Alpern, Problem 6](https://diamhomes.ewi.tudelft.nl/~rfokkink/rendezvousproblems.pdf#page=4) |
| Finite-horizon approximation | The exact truncated minima converge to the ordinary unrestricted value with a geometric error bound. Two consecutive truncated minima give an a posteriori error estimate. [Proof](notes/horizon.md) |

The ordinary upper strategy refines Donglei Du's published 18-visit law. The river strategies were constructed separately. Both players can implement each strategy from their own locations, a private random labeling and a private choice of schedule. The proof of strict river improvement uses Du's unrestricted lower bound. [Original verification archive](https://github.com/Duke1968/mozart-cafe-verification/releases/tag/v1.0.0)

## Reproduce the calculations

From a checkout with Python 3 and NumPy, run

```sh
python certificates/verify.py
```

The verifier reads the three schedule tables, enumerates all pairs of schedules and relative labelings, and checks the exact rational results by integer arithmetic. The [short river certificate](certificates/river-simple.csv) assigns equal probability to every row. [Counting formula and exact totals](notes/four-cafe.md)
