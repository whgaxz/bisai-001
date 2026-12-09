# Shortest Path Blitz — solver entry

A Python 3.13 shortest-path solver for the make.fun "Shortest Path Blitz:
Fastest Solver Wins" bounty. Queries are grouped by source; one heapq
Dijkstra runs per distinct source and stops once that source's targets
are settled, sharing one distance table whose reached entries are reset
after each source.

[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/whgaxz/bisai-001/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
