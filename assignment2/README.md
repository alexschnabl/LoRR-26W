# Assignment 2

Beat the assignment 1 scheduler and executor with clingo.

| Folder | Goal |
| --- | --- |
| [scheduler/](scheduler/) | Better scheduler with clingo |
| [executor/](executor/) | Better executor with clingo |
| [eval/](eval/) | All settings of assignment 1, 5 delay seeds |

```bash
python3 -m venv --system-site-packages .venv && .venv/bin/pip install clingo
assignment2/run.sh --scheduler scheduler/NAME --executor executor/NAME -i <instance>
```

## Results

Completed tasks, 1000 ticks, mean of 3 delay seeds. Heavy delays: random map with `pDelay` 0.1.

Schedulers with C++ executor, random map:

| Scheduler | Completed tasks |
| --- | ---: |
| 01_basic | 681 |
| hungarian (best of assignment 1) | 737 |
| 02_heuristic | 749 |
| 03_swapping | 780 |

Executors with C++ scheduler:

| Executor | Random | Heavy delays | Room | Maze |
| --- | ---: | ---: | ---: | ---: |
| cell_queue (best of assignment 1) | 676 | 393 | 147 | 98 |
| 01_cell_queue | 687 | 388 | 141 | 95 |
| C++ default | 695 | 534 | 148 | 96 |
| 02_window | 725 | 552 | 166 | 101 |

Mean of 5 delay seeds. New scheduler: 03_swapping, new executor: 02_window, the rest from assignment 1 (hungarian, cell_queue).

| Setting | C++ default | assignment 1 | new executor | new scheduler | both new |
| --- | ---: | ---: | ---: | ---: | ---: |
| default (random map, 400 robots) | 691 | 718 | 765 | 767 | 819 |
| maze map, 40 robots | 92 | 103 | 107 | 112 | 121 |
| room map, 150 robots | 153 | 155 | 177 | 175 | 208 |
| teamSize 100 | 212 | 210 | 227 | 228 | 241 |
| teamSize 200 | 401 | 408 | 433 | 432 | 456 |
| numTasksReveal 1.0 | 544 | 582 | 613 | 628 | 664 |
| numTasksReveal 3.0 | 929 | 946 | 953 | 989 | 1021 |
| agentCounter 1 | 1526 | 1268 | 1670 | 1327 | 1711 |
| agentCounter 10 | 177 | 206 | 210 | 212 | 226 |
| pDelay 0 | 711 | 742 | 774 | 790 | 840 |
| pDelay 0.1 | 528 | 425 | 577 | 445 | 607 |
| planning time 500 ms | 683 | 510 | 722 | 554 | 779 |
| planning time 2000 ms | 636 | 673 | 681 | 704 | 723 |
