"""
02_heuristic.py — like 01_basic.py, but clingo starts with the shortest distances (02_heuristic.lp).

Every task is also offered to its nearest robots, otherwise all robots only get to choose between the same short tasks
"""
from importlib import import_module
from pathlib import Path

basic = import_module("01_basic")


class pyTaskScheduler(basic.pyTaskScheduler):
    rules = basic.pyTaskScheduler.rules + Path(__file__).with_name("02_heuristic.lp").read_text(encoding="utf-8")
    options = ["--heuristic=Domain"]    # use heuristic in clingo 
    nearest_tasks = 10
    nearest_robots = 10    # robots per task given to clingo
    solve_time = 0.2

    def candidates(self, costs):
        pairs = super().candidates(costs)

        # the nearest robots of every task
        robots = {}
        for agent, row in costs.items():
            for cost, task in row:
                robots.setdefault(task, []).append((cost, agent))
        for task, row in robots.items():
            pairs += [(agent, task, cost) for cost, agent in sorted(row)[:self.nearest_robots]]
        return pairs
