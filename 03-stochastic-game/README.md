# Multi-stage stochastic game

## Problem

Two players with opposite interests play a game that has four possible states. In each state both choose one of two moves. The pair of moves gives an immediate payoff and may lead to another state with a known probability, otherwise the game ends. The task is to find the value of each state and the optimal strategy of both players.

| State | A1 B1 | A1 B2 | A2 B1 | A2 B2 |
|---|---|---|---|---|
| G1 | -2 | 4 | 1 + 0.5·G2 | -2 + 0.7·G4 |
| G2 | -3 + 0.5·G1 | 4 + 0.6·G3 | 1 | -1 + 0.1·G4 |
| G3 | 5 + 0.3·G2 | -2 | -1 + 0.5·G1 | 2 + 0.4·G4 |
| G4 | -3 | -4 + 0.1·G3 | -4 + 0.2·G2 | -1 + 0.9·G1 |

For example, 1 + 0.5·G2 means a payoff of 1 and a 50% chance that the game continues in state G2.

## Where it appears

Two competitors who set prices or launch campaigns in several rounds are in this position: a move brings a result now and also changes the starting point of the next round.

## Solution

1. All state values start at zero.
2. With the current values, each state becomes an ordinary matrix game. It is converted to a linear program and solved with a simplex method written from scratch.
3. The new values are put back into the matrices, and the steps repeat until no value changes by more than 0.01. This takes five iterations.

| State | Value | Player A's strategy | Player B's strategy |
|---|---|---|---|
| G1 | -0.409 | (0.468, 0.532) | (0.735, 0.265) |
| G2 | -0.019 | (0.242, 0.758) | (0.562, 0.438) |
| G3 | 0.118 | (0.213, 0.787) | (0.303, 0.697) |
| G4 | -3.274 | (0.727, 0.273) | (0.723, 0.277) |

The first iteration prints every simplex table, so the calculation can be followed by hand.

## Conclusion

- The solution in every state is a mixed strategy: each player should vary the moves with the given probabilities, because a predictable choice could be exploited.
- G2 and G3 are close to balanced. G4 is clearly unfavourable for player A, who loses about 3.27 on average from there. The strategies in the other states already take this risk into account.
