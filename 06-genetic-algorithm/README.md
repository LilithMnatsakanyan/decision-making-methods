# Module allocation with a genetic algorithm

## Problem

Twenty software modules have to be placed in three levels of memory. Each module has a size and a different reading time on each level. The levels hold 20, 30 and 50 units, while the modules take 86 in total. The task is to minimize the total reading time without exceeding any level.

## Where it appears

The first level is fast and small, like a cache, and the last is slow and large, like a disk. The same trade-off appears when goods are placed in a warehouse, or data are split between fast and cheap storage. With 20 modules there are 3²⁰, about 3.5 billion, possible placements.

## Solution

- **Encoding:** a list of 20 numbers, the level of each module.
- **Fitness:** total reading time plus a penalty of 100 for each unit over capacity.
- **Selection:** tournament of three.
- **Crossover:** uniform, with probability 0.8.
- **Mutation:** move a module to a neighbouring level, with probability 0.05 per module.
- **Elitism:** the two best solutions pass on unchanged.
- **Run:** a population of 60 over 300 generations.

![Best and average fitness by generation](convergence.png)

The main run (seed 11) gives a total time of 386:

| Level | Modules | Used | Capacity |
|---|---|---|---|
| 1 | 2, 8, 12, 16, 17, 18, 19, 20 | 20 | 20 |
| 2 | 6, 7, 9, 11, 15 | 30 | 30 |
| 3 | 1, 3, 4, 5, 10, 13, 14 | 36 | 50 |

Five more runs with seeds 1 to 5 give 385, 385, 384, 385 and 386.

## Conclusion

- The exact minimum, found separately with integer linear programming (`scipy.optimize.milp`), is 382. The genetic algorithm comes within 0.5 to 1% of it.
- A genetic algorithm does not guarantee the optimum, so the gap is expected. For this size the exact method is the better choice. The genetic algorithm is useful when the problem is too large or irregular for exact methods.
- In all the runs the two fast levels are filled completely and the free space stays on the slow one.
