# Decision-making methods

Coursework on decision-making and optimization at the National Polytechnic University of Armenia. Each folder takes one type of decision problem, solves it in Python and explains the result.

The assignments were set and submitted in Armenian, so the comments, printed output and chart labels in the code are in Armenian. The README in each folder explains the problem, the solution and the conclusion in English.

| Folder | Question | Method |
|---|---|---|
| [01-decision-analysis](01-decision-analysis) | Which option to choose when the future is uncertain, and does the data support the choice? | Twelve decision criteria, their level lines, linear regression with an F-test |
| [02-multi-objective-optimization](02-multi-objective-optimization) | How to balance two conflicting goals under constraints? | Weighted sum and coordinate descent |
| [03-stochastic-game](03-stochastic-game) | How to act against an opponent when each move can change the situation? | Matrix games solved with the simplex method, iterated to convergence |
| [04-equipment-replacement](04-equipment-replacement) | In which years should a machine be kept or replaced? | Dynamic programming |
| [05-linear-integer-programming](05-linear-integer-programming) | How to use limited resources for the highest profit? | Graphical method, simplex, duality, branch and bound |
| [06-genetic-algorithm](06-genetic-algorithm) | Which modules to place in fast memory and which in slow memory? | Genetic algorithm |

Folder 01 is from autumn 2025, folders 02 to 06 from autumn 2026. All data are small teaching examples, not real measurements. The practical settings in the READMEs show where such a problem appears.

## Running it

```bash
pip install -r requirements.txt
jupyter notebook
```

Folders 02 and 03 are plain scripts:

```bash
cd 02-multi-objective-optimization && python weighted_sum_coordinate_descent.py
cd 03-stochastic-game && python stochastic_game.py
```

Some charts use the Sylfaen font for Armenian text, which comes with Windows. On other systems matplotlib falls back to its default font.
