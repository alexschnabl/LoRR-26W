"""
01_cell_queue.py — cell_queue.py from assignment 1, but clingo decides who moves (01_cell_queue.lp).
"""
import sys
from pathlib import Path

import clingo
import MAPF

sys.path.append(str(Path(__file__).resolve().parents[2] / "assignment1" / "ex2"))
import cell_queue


class pyExecutor(cell_queue.pyExecutor):
    rules = Path(__file__).with_name("01_cell_queue.lp").read_text(encoding="utf-8")
    options = []    # clingo options

    def make_facts(self):
        # next move of every robot, queue of next cell
        facts = []
        for robot, state in enumerate(self.env.system_states):
            staged = self.env.staged_actions[robot]
            if len(staged) == 0:
                continue
            if staged[0] != MAPF.Action.FW:
                facts.append(f"turns({robot}).")
                continue

            cell = state.location + cell_queue.DELTA[state.orientation]
            facts.append(f"enters({robot},{cell}).")
            for pos, other in enumerate(self.cell_queue.get(cell, [])):
                facts.append(f"queue({cell},{pos},{other}).")
        return "\n".join(facts)

    def solve(self, rules, facts):
        ctl = clingo.Control(self.options)
        ctl.add("base", [], rules)
        ctl.add("base", [], facts)
        ctl.ground([("base", [])])

        # keep only latest answer
        atoms = []

        def on_model(model):
            atoms.clear()
            atoms.extend(model.symbols(shown=True))

        ctl.solve(on_model=on_model)
        return atoms

    def next_command(self, exec_time_limit: int) -> list:
        # update queues like assignment 1, ignore its commands
        super().next_command(exec_time_limit)

        go = {atom.arguments[0].number for atom in self.solve(self.rules, self.make_facts())}
        return [MAPF.ExecutionCommand.GO if robot in go else MAPF.ExecutionCommand.STOP
                for robot in range(self.env.num_of_agents)]
