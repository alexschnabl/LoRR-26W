# Assignment 1

Due 10.12.2026.

| Exercise | Goal |
| --- | --- |
| [0](ex0/) | Explore the default system |
| [1](ex1/) | Better scheduler |
| [2](ex2/) | Better executor |

Run with `assignment1/run.sh --scheduler ex1/NAME --executor ex2/NAME -i <instance>`.

## Results

Completed tasks, `random-example_400`, 1000 ticks.

| Scheduler | Completed tasks |
| --- | ---: |
| naive | 426 |
| greedy_bfs | 679 |
| greedy_manhattan | 686 |
| greedy_bfs_precompute | 693 |
| C++ default | 697 |
| hungarian | 738 |

| Executor | Completed tasks |
| --- | ---: |
| naive | 0 |
| always_go | 145 |
| cell_queue | 659 |
| C++ default | 697 |

Mean of 5 delay seeds. Scheduler: hungarian, executor: cell_queue, the rest naive.

| Setting | naive | scheduler | executor | both | C++ default |
| --- | ---: | ---: | ---: | ---: | ---: |
| default (random map, 400 robots) | 0 | 1 | 404 | 718 | 691 |
| maze map, 40 robots | 0 | 0 | 62 | 103 | 92 |
| room map, 150 robots | 0 | 0 | 28 | 155 | 153 |
| teamSize 100 | 0 | 0 | 135 | 210 | 212 |
| teamSize 200 | 0 | 0 | 243 | 408 | 401 |
| numTasksReveal 1.0 | 0 | 0 | 401 | 582 | 544 |
| numTasksReveal 3.0 | 0 | 1 | 407 | 946 | 929 |
| agentCounter 1 | 0 | 6 | 819 | 1268 | 1526 |
| agentCounter 10 | 0 | 0 | 29 | 206 | 177 |
| pDelay 0 | 0 | 2 | 432 | 742 | 711 |
| pDelay 0.1 | 0 | 1 | 163 | 425 | 528 |
| planning time 500 ms | 0 | 0 | 239 | 510 | 683 |
| planning time 2000 ms | 0 | 2 | 367 | 673 | 636 |
