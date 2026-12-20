# Fastest Python 3.13 Maze Shortest Path

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/competitions/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ChristaNavisa/maze-shortest-path-r3final-20261220/rank.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ChristaNavisa/maze-shortest-path-r3final-20261220/reward.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Level-by-level breadth-first search over a padded byte grid: walls, newlines
and the border share one marker value, visited cells are marked in the grid
itself, and no distance array or tuple queue is allocated. Mazes with a
middle wall density use a bidirectional variant expanding the smaller
frontier, and sparse mazes use a Manhattan-guided heap search with an
expansion cap that falls back to breadth-first when the guide misleads.
Wall-free and straight-line mazes answer with the Manhattan distance
directly.

Reads the mazes from `/input/<id>.in` and writes one answer per maze to
`/output/<id>.out`.
