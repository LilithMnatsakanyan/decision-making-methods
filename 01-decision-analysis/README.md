# Decision analysis

Three problems on choosing under uncertainty: comparing options with standard criteria, seeing the same criteria on a plane, and testing whether a relation in the data can support a decision.

| | Notebook | Content |
|---|---|---|
| 1 | [criteria_optimistic_neutral_compromise](criteria_optimistic_neutral_compromise.ipynb) | Criteria that need no probabilities |
| 2 | [criteria_minimax_bayes_laplace_savage](criteria_minimax_bayes_laplace_savage.ipynb) | The three classical criteria |
| 3 | [criteria_hurwicz_hodges_lehmann_germeyer](criteria_hurwicz_hodges_lehmann_germeyer.ipynb) | Criteria with an adjustable attitude to risk |
| 4 | [criteria_bl_mm_bl_s_product](criteria_bl_mm_bl_s_product.ipynb) | Two-step criteria and the product criterion |
| 5 | [level_lines_optimistic_neutral](level_lines_optimistic_neutral.ipynb) | Level lines, first set of options |
| 6 | [level_lines_minimax_bayes_laplace_savage](level_lines_minimax_bayes_laplace_savage.ipynb) | Level lines, second set of options |
| 7 | [level_lines_hurwicz](level_lines_hurwicz.ipynb) | Level lines of the Hurwicz criterion |
| 8 | [multiple_linear_regression](multiple_linear_regression.ipynb) | Regression with two factors and an F-test |

## A. Decision criteria under uncertainty

### Problem

There are six options and five possible external conditions. The result of every option under every condition is known, but not which condition will occur. The task is to choose an option with each of the standard criteria and compare the choices.

| | F1 | F2 | F3 | F4 | F5 |
|---|---|---|---|---|---|
| Option 1 | 1 | 2 | 3 | 4 | 5 |
| Option 2 | 55 | 44 | 88 | 3 | 2 |
| Option 3 | 4 | 5 | 0 | 90 | 5 |
| Option 4 | 6 | 9 | 8 | 7 | 1 |
| Option 5 | 3 | 5 | 4 | 8 | 7 |
| Option 6 | 1 | 1 | 1 | 1 | 1 |

### Where it appears

A company choosing between suppliers, products or investments faces the same table: the rows are the choices, the columns are market scenarios, and the numbers are profits. The criteria differ in how much risk they accept and in whether they use scenario probabilities.

### Solution

| Criterion | Rule | Choice | Notebook |
|---|---|---|---|
| Optimistic | Largest possible result | 3 | [1](criteria_optimistic_neutral_compromise.ipynb) |
| Neutral | Largest average | 2 | [1](criteria_optimistic_neutral_compromise.ipynb) |
| Compromise | Largest mean of the best and worst result | 2 and 3 | [1](criteria_optimistic_neutral_compromise.ipynb) |
| Minimax (Wald) | Best worst case | 5 | [2](criteria_minimax_bayes_laplace_savage.ipynb) |
| Bayes-Laplace | Largest expected result | 2 | [2](criteria_minimax_bayes_laplace_savage.ipynb) |
| Savage | Smallest maximum regret | 4 | [2](criteria_minimax_bayes_laplace_savage.ipynb) |
| Hurwicz, c = 0.3 | Weighted mix of the worst and best result | 3 | [3](criteria_hurwicz_hodges_lehmann_germeyer.ipynb) |
| Hodges-Lehmann, ν = 0.125 | Weighted mix of the expected and worst result | 2 | [3](criteria_hurwicz_hodges_lehmann_germeyer.ipynb) |
| Germeyer | Best worst case, adjusted for probabilities | 2 | [3](criteria_hurwicz_hodges_lehmann_germeyer.ipynb) |
| BL(MM), ε = 5 | Bayes-Laplace among options with acceptable minimax risk | 2 | [4](criteria_bl_mm_bl_s_product.ipynb) |
| BL(S), ε = 5 | Bayes-Laplace among options with acceptable regret | 2 | [4](criteria_bl_mm_bl_s_product.ipynb) |
| Product | Largest product of the results | 2 | [4](criteria_bl_mm_bl_s_product.ipynb) |

The probabilities are a random distribution with a fixed seed: 0.452, 0.030, 0.353, 0.015 and 0.149.

### Conclusion

There is no single best option without stating the attitude to risk:

- Option 2 is chosen by all the criteria that use probabilities, because its high results fall under F1 and F3, the two most likely conditions.
- Option 5 has the best worst case (3), so it suits a one-time decision where a bad result cannot be accepted.
- Option 3 leads only when the best case carries a large weight: its result of 90 occurs under F4, which has a probability of 1.5%.
- Option 4 has the smallest maximum regret, but the margin is narrow (83 against 84 for option 5).

## B. Geometry of the decision criteria

### Problem

With only two external conditions, every option is a point (u, v): u is its result under the first condition and v under the second. A criterion K(u, v) splits the plane into level lines K(u, v) = k. The task is to draw these lines, move them in the direction of improvement and find the option they reach last.

### Where it appears

Two scenarios, such as high and low demand, are a common first step in planning. The picture shows why two decision makers with the same data can choose differently: the shape of the line is their attitude to risk.

### Solution

`level_lines.py` draws the level lines of any criterion and marks the best option. The notebooks apply it to two sets of ten options.

| Optimistic: max(u, v) | Neutral: u + v |
|---|---|
| ![Optimistic criterion](images/optimistic.gif) | ![Neutral criterion](images/neutral.gif) |

| Minimax: min(u, v) | Bayes-Laplace: 0.4u + 0.6v |
|---|---|
| ![Minimax criterion](images/minimax.gif) | ![Bayes-Laplace criterion](images/bayes_laplace.gif) |

| Savage: max(9 - u, 9 - v), minimized | Hurwicz: 0.3 min(u, v) + 0.7 max(u, v) |
|---|---|
| ![Savage criterion](images/savage.gif) | ![Hurwicz criterion](images/hurwicz.gif) |

| Criterion | Best value | Chosen option | Notebook |
|---|---|---|---|
| Optimistic | 8 | (5, 8) | [5](level_lines_optimistic_neutral.ipynb) |
| Neutral | 13 | (5, 8) | [5](level_lines_optimistic_neutral.ipynb) |
| Minimax | 6 | (6, 9) | [6](level_lines_minimax_bayes_laplace_savage.ipynb) |
| Bayes-Laplace, q = 0.4 | 7.8 | (6, 9) | [6](level_lines_minimax_bayes_laplace_savage.ipynb) |
| Savage | 3 | (6, 9) | [6](level_lines_minimax_bayes_laplace_savage.ipynb) |
| Hurwicz, c = 0.3 | 8.1 | (6, 9) | [7](level_lines_hurwicz.ipynb) |

### Conclusion

- In each data set one option is strong under both conditions, so all the criteria applied to it agree with the chosen parameters. With other parameters the choice can change: if the first condition becomes much more likely, Bayes-Laplace selects (9, 1) in the second set.
- Straight lines (neutral, Bayes-Laplace) allow a loss under one condition to be offset by a gain under the other. Corner-shaped lines (minimax, Savage) are decided by the worse of the two conditions.
- The Hurwicz line bends at u = v, and the parameter c sets how sharply.

## C. Multiple linear regression

### Problem

Ten observations of two factors, x1 and x2, and an outcome y are given. The task is to estimate the model y = b0 + b1·x1 + b2·x2, measure how much of the variation it explains, and test whether the relation is statistically significant.

### Where it appears

Before a decision is based on a relation, for example how price and advertising affect sales, it has to be shown that the relation is not a result of chance.

### Solution

1. The data are synthetic: y is generated from known coefficients (2, 0.5, -1.2) plus random noise, so the estimates can be compared with the true values.
2. The coefficients are found from the normal equations, β = (XᵀX)⁻¹Xᵀy.
3. The total variation is split into the part explained by the regression and the residual part.
4. Fisher's F statistic is compared with the table value for a 5% significance level and (2, 7) degrees of freedom.

| | b0 | b1 | b2 |
|---|---|---|---|
| True | 2 | 0.5 | -1.2 |
| Estimated | 1.889 | 0.573 | -1.276 |

| R² | Residual variance | F | Critical F |
|---|---|---|---|
| 96.82% | 0.392 | 106.51 | 4.74 |

### Conclusion

- F is above the critical value, so the regression is statistically significant.
- The outcome grows by about 0.57 for each unit of x1 and falls by about 1.28 for each unit of x2, with the other factor held fixed.
- The high R² is expected here, because the data were generated from a linear model with little noise.
