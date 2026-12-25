# Executor

Beat the cell queue executor with clingo.

```bash
assignment2/run.sh --executor executor/02_window -i Start-Kit/example_problems/random.domain/random-example_400.json -s 1000 -c 3
```

Completed tasks, 1000 ticks, mean of 3 delay seeds, C++ scheduler. Heavy delays: random map with `pDelay` 0.1.

| Executor | Random | Heavy delays | Room | Maze |
| --- | ---: | ---: | ---: | ---: |
| cell_queue (best of assignment 1) | 676 | 393 | 147 | 98 |
| 01_cell_queue | 687 | 388 | 141 | 95 |
| C++ default | 695 | 534 | 148 | 96 |
| 02_window | 725 | 552 | 166 | 101 |
