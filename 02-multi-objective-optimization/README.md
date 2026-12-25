# Multi-objective optimization

## Problem

Minimize two functions at the same time:

- f1(x) = (x1 - 2)² + (x2 - 4)²
- f2(x) = x1² + (x2 + 3)²

subject to (x1 + 5)² + (x2 - 1)² ≤ 9 and x1 ≤ -4.

The functions have their minima at different points, (2, 4) and (0, -3), and neither point satisfies the constraints.

## Where it appears

Many decisions have goals that pull in different directions, such as cost and quality. A location problem is a direct example: place a warehouse as close as possible to two customers while staying inside the permitted area.

## Solution

1. The two goals are combined into one function with weights: F = 0.5·f1 + 0.5·f2.
2. F is minimized with coordinate descent. The method tries a step along each axis, accepts it if the point is allowed and F decreases, and halves the step when no move helps.
3. The search stops when the step is below 0.001.

![Feasible region, level lines of F and the search path](solution.png)

The search starts at (-5, 1), where F = 49.5, and reaches x* = (-4, 0.5) in two moves.

| f1 | f2 | F |
|---|---|---|
| 48.25 | 28.25 | 38.25 |

## Conclusion

- The solution lies on the boundary x1 = -4. Without constraints the minimum of F would be at (1, 0.5), so this constraint is the one that limits the result.
- The weights decide the compromise. Equal weights treat both goals as equally important, and other weights move the solution towards one of them.
- The input section at the top of the script can be changed to solve another problem with any number of variables and goals. The chart is drawn for two variables.
