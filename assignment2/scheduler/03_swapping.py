"""
03_swapping.py — 02_heuristic.py + robots swap tasks not started yet.

Pick 5 nearby robots, clingo reassigns their tasks, repeat until time is up
"""
import random
from importlib import import_module
from time import perf_counter

heuristic = import_module("02_heuristic")


class pyTaskScheduler(heuristic.pyTaskScheduler):
    group_size = 5     # robots per group
    swap_time = 0.2    # sec
    min_dist = 2       # closer robots keep their task

    def candidates(self, costs):
        if len(costs) > self.group_size:
            return super().candidates(costs)

        # nearest tasks per robot
        pairs = []
        for agent, row in costs.items():
            pairs += [(agent, task, cost) for cost, task in sorted(row)[:self.group_size]]
        return pairs

    def plan(self, time_limit: int) -> list:
        # assign free robots
        schedule = super().plan(time_limit)

        # robots that can swap have a task but not reached first stop yet
        locs = {}
        for agent, task in enumerate(schedule):
            if task != -1 and self.env.task_pool[task].idx_next_loc == 0:
                agent_loc = self.env.curr_states[agent].location
                if self.true_dist(agent_loc, self.env.task_pool[task].locations[0]) > self.min_dist:
                    locs[agent] = agent_loc
        free_tasks = set(self.env.task_pool) - set(schedule)

        # pick 5 close robots, reassign their tasks, repeat until time up
        end = perf_counter() + self.swap_time
        while locs and perf_counter() < end:
            first_loc = locs[random.choice(list(locs))]
            group = sorted(locs, key=lambda agent: self.true_dist(locs[agent], first_loc))[:self.group_size]

            free_tasks.update(schedule[agent] for agent in group)
            for agent, task in self.solve(self.make_facts(group, list(free_tasks))).items():
                schedule[agent] = task
            free_tasks.difference_update(schedule[agent] for agent in group)
        return schedule
