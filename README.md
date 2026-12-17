# Fastest Python Maze Shortest-Path Solver

[![Maze](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![Rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/dxiao0438-prog/maze-solver-20261218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/dxiao0438-prog/maze-solver-20261218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Level-synchronous BFS directly on the input bytes: walls and row
newlines are pre-marked visited with a C-speed `bytes.translate`, the
queue is a plain list of flat indices, and the search stops the moment
the exit cell is reached.
