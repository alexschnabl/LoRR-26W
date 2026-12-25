# Scheduler

Beat the Hungarian scheduler with clingo.

```bash
assignment2/run.sh --scheduler scheduler/03_swapping -i Start-Kit/example_problems/random.domain/random-example_400.json -s 1000 -c 3
```

Mean of 3 delay seeds, C++ executor.

| Scheduler | Completed tasks |
| --- | ---: |
| 01_basic | 681 |
| hungarian (best of assignment 1) | 737 |
| 02_heuristic | 749 |
| 03_swapping | 780 |
