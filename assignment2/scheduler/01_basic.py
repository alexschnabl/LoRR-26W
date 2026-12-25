"""
01_basic.py — clingo assigns all free robots and free tasks at once (01_basic.lp).

Clingo gets the nearest tasks of every free robot and returns the best assignment found in time.
The BFS distances come from the Hungarian scheduler of assignment 1
"""
import sys
from pathlib import Path
from threading import Timer

import clingo

sys.path.append(str(Path(__file__).resolve().parents[2] / "assignment1" / "ex1"))
import hungarian


class pyTaskScheduler(hungarian.pyTaskScheduler):
    # from assignment 1
    rules = Path(__file__).with_name("01_basic.lp").read_text(encoding="utf-8")
    options = []         # clingo options
    nearest_tasks = 5    # tasks per robot given to clingo
    solve_time = 0.5     # sec

    def calc_costs(self, agents, tasks):
        trips = []
        for task in tasks:
            first_loc = self.env.task_pool[task].locations[0]
            trips.append((task, first_loc, self.calc_task_distance(first_loc, task)))

        # costs[agent] = (total distance, task) for every task
        costs = {}
        for agent in agents:
            agent_loc = self.env.curr_states[agent].location
            costs[agent] = [(self.true_dist(agent_loc, first_loc) + trip, task) for task, first_loc, trip in trips]
        return costs

    def candidates(self, costs):
        # the nearest tasks of every robot
        pairs = []
        for agent, row in costs.items():
            pairs += [(agent, task, cost) for cost, task in sorted(row)[:self.nearest_tasks]]
        return pairs

    def make_facts(self, agents, tasks):
        facts = [f"agent({agent})." for agent in agents]
        facts += [f"task({task})." for task in tasks]
        for agent, task, cost in self.candidates(self.calc_costs(agents, tasks)):
            facts.append(f"cost({agent},{task},{cost}).")
        return "\n".join(facts)

    def solve(self, facts):
        ctl = clingo.Control(self.options)
        ctl.add("base", [], self.rules)
        ctl.add("base", [], facts)
        ctl.ground([("base", [])])

        # keep the latest as its always the best
        assignment = {}

        def on_model(model):
            assignment.clear()
            for atom in model.symbols(shown=True):
                agent, task = atom.arguments
                assignment[agent.number] = task.number

        timer = Timer(self.solve_time, ctl.interrupt)
        timer.start()
        ctl.solve(on_model=on_model)
        timer.cancel()
        return assignment

    def plan(self, time_limit: int) -> list:
        schedule = list(self.env.curr_task_schedule)
        agents = [agent for agent, task in enumerate(schedule) if task == -1]
        tasks = [task.task_id for task in self.env.task_pool.values() if task.agent_assigned == -1]
        if not agents or not tasks:
            return schedule

        for agent, task in self.solve(self.make_facts(agents, tasks)).items():
            schedule[agent] = task
        return schedule
