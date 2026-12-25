# Linear and integer programming

## Problem

Maximize f = 2x1 + 4x2 subject to

- x1 + 2x2 ≤ 8
- 3x1 + 4.5x2 ≤ 12
- x1, x2 ≥ 0

The task is to solve the problem graphically and with the simplex method, solve the dual problem, and then find the best solution in whole numbers.

## Where it appears

This is the form of a production plan: x1 and x2 are the quantities of two products, 2 and 4 are their profits, and the constraints are the available resources, such as material and machine hours. Whole numbers are needed when a product cannot be made in parts.

## Solution

1. **Graphical method.** The optimum of a linear problem lies at a corner of the feasible region, so f is compared at the corners.
2. **Simplex method.** The tables are calculated in exact fractions, and every step is printed.
3. **Dual problem.** Its solution gives the value of one extra unit of each resource.
4. **Branch and bound.** The problem is split on a fractional variable until the best whole-number solution is found.

![Feasible region, level lines and both optimal points](graphical_solution.png)

| | x1 | x2 | f |
|---|---|---|---|
| Continuous optimum | 0 | 8/3 | 32/3 ≈ 10.67 |
| Rounded down | 0 | 2 | 8 |
| Integer optimum | 1 | 2 | 10 |

The continuous and dual solutions are checked with `scipy`, and the integer solution by listing all feasible whole-number points.

![Branch and bound tree](branch_and_bound_tree.png)

## Conclusion

- The first resource is not a limit: 8/3 of it stays unused, and its dual value is 0.
- The second resource sets the result. One extra unit of it raises the profit by 8/9, so this is the resource to expand.
- Rounding is not a substitute for integer optimization. Rounding up breaks a constraint, and rounding down gives 8 instead of 10.
