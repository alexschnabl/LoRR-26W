# LoRR-26W

Advanced Topics of Artificial Intelligence, winter semester 2026/27.
Multi-agent planning on the [League of Robot Runners](https://www.leagueofrobotrunners.org/) simulator.

| Folder | Content |
| --- | --- |
| [assignment1/](assignment1/) | scheduler and executor in Python |
| [assignment2/](assignment2/) | scheduler and executor with clingo |
| Start-Kit/ | LoRR Start-Kit v3.1.0 |
| PlanViz/ | visualiser (submodule) |
| tools/ | PlanViz launcher, WSL shortcut |

Clone with `git clone --recurse-submodules https://github.com/alexschnabl/LoRR-26W.git`.
Needs Linux or WSL with CMake, Boost and pybind11 ≥ 3.0.1.

## Results

Completed tasks, 1000 ticks.

Best scheduler and executor of each assignment, mean of 5 delay seeds.

| Setting | C++ default | Assignment 1 | Assignment 2 |
| --- | ---: | ---: | ---: |
| default (random map, 400 robots) | 691 | 718 | 819 |
| maze map, 40 robots | 92 | 103 | 121 |
| room map, 150 robots | 153 | 155 | 208 |
| teamSize 100 | 212 | 210 | 241 |
| teamSize 200 | 401 | 408 | 456 |
| numTasksReveal 1.0 | 544 | 582 | 664 |
| numTasksReveal 3.0 | 929 | 946 | 1021 |
| agentCounter 1 | 1526 | 1268 | 1711 |
| agentCounter 10 | 177 | 206 | 226 |
| pDelay 0 | 711 | 742 | 840 |
| pDelay 0.1 | 528 | 425 | 607 |
| planning time 500 ms | 683 | 510 | 779 |
| planning time 2000 ms | 636 | 673 | 723 |

### [Assignment 1](assignment1/)

Random map, 400 robots, the other component is the C++ default.

| [Scheduler](assignment1/ex1/) | Idea | Completed tasks |
| --- | --- | ---: |
| [naive](assignment1/ex1/naive.py) | open task with lowest id | 426 |
| [greedy_bfs](assignment1/ex1/greedy_bfs.py) | smallest total distance with BFS | 679 |
| [greedy_manhattan](assignment1/ex1/greedy_manhattan.py) | smallest total Manhattan distance | 686 |
| [greedy_bfs_precompute](assignment1/ex1/greedy_bfs_precompute.py) | same, BFS before the simulation starts | 693 |
| C++ default | | 697 |
| [hungarian](assignment1/ex1/hungarian.py) | best assignment for all free robots | 738 |

| [Executor](assignment1/ex2/) | Idea | Completed tasks |
| --- | --- | ---: |
| [naive](assignment1/ex2/naive.py) | random GO or STOP | 0 |
| [always_go](assignment1/ex2/always_go.py) | always GO | 145 |
| [cell_queue](assignment1/ex2/cell_queue.py) | keep planned order at every cell | 659 |
| C++ default | | 697 |

### [Assignment 2](assignment2/)

Random map, 400 robots, the other component is the C++ default, mean of 3 delay seeds.

| [Scheduler](assignment2/scheduler/) | Idea | Completed tasks |
| --- | --- | ---: |
| [01_basic](assignment2/scheduler/01_basic.py) | clingo assigns all free robots | 681 |
| hungarian (best of assignment 1) | | 737 |
| [02_heuristic](assignment2/scheduler/02_heuristic.py) | shortest distances first | 749 |
| [03_swapping](assignment2/scheduler/03_swapping.py) | nearby robots swap tasks | 780 |

| [Executor](assignment2/executor/) | Idea | Completed tasks |
| --- | --- | ---: |
| cell_queue (best of assignment 1) | | 676 |
| [01_cell_queue](assignment2/executor/01_cell_queue.py) | cell_queue with clingo | 687 |
| C++ default | | 695 |
| [02_window](assignment2/executor/02_window.py) | drop moves that do not fit in the next window | 725 |

MIT license.
