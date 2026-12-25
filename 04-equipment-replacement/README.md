# Equipment replacement

## Problem

At the start of each year a company decides whether to keep a machine or replace it with a new one. As the machine ages, its yearly profit r(t) and its resale value s(t) both fall. A new machine costs 18. The task is to find the plan with the highest total profit over six years, starting with a one-year-old machine.

| Age t | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Profit r(t) | 18 | 16 | 15 | 13 | 9 | 7 | 4 |
| Resale value s(t) | 14 | 13 | 10 | 9 | 8 | 7 | 5 |

The assignment does not give the planning period or the starting age. Six years and age one are assumptions.

## Where it appears

The same question comes up for vehicles, production lines and computer hardware: replacing too early wastes the remaining useful life, and replacing too late loses profit.

## Solution

The problem is solved backwards, from the last year to the first. For each year i and each age t the best total profit until the end is

F_i(t) = max( r(t) + F_{i+1}(t+1), s(t) - 18 + r(0) + F_{i+1}(1) )

The first term is keeping the machine and the second is replacing it.

![Best total profit by year and age](decision_table.png)

In the table, rows are years and columns are ages. Red means replace, black means keep (or a tie). Solid circles show the main plan, dashed circles the other optimal plans.

## Conclusion

The highest total profit is 84, and three plans reach it:

| Plan | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Year 6 |
|---|---|---|---|---|---|---|
| 1 | keep | keep | replace | keep | keep | keep |
| 2 | keep | keep | replace | replace | keep | keep |
| 3 | replace | keep | keep | replace | keep | keep |

- Plan 1 needs one replacement and the others need two, so it is the simplest to carry out.
- In every year except the last, a machine that is three years old or older should be replaced.
- In the last year keeping is better up to age four, because a new machine would have no time to pay off.
