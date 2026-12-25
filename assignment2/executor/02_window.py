"""
02_window.py — 01_cell_queue.py + drop staged moves that do not fit in next window (02_window.lp).

Late robots no longer collect moves, planner continues from where they really are
"""
from importlib import import_module
from pathlib import Path

import MAPF

queue_stage = import_module("01_cell_queue")
cell_queue = queue_stage.cell_queue    # assignment 1


class pyExecutor(queue_stage.pyExecutor):
    window_rules = Path(__file__).with_name("02_window.lp").read_text(encoding="utf-8")
    options = ["--heuristic=Domain"]    # use heuristic in clingo

    def initialize(self, preprocess_time_limit: int):
        super().initialize(preprocess_time_limit)
        self.max_moves_per_window += 1    # like C++ default

    def follow_paths(self, staged_actions):
        # paths[robot] = (cell, orientation) after every move
        # visits[cell, robot] = (enter move, leave move) for every visit
        paths = []
        visits = {}
        for robot, state in enumerate(self.env.system_states):
            loc, ori, enter = state.location, state.orientation, 0
            path = [(loc, ori)]
            for move, a in enumerate(staged_actions[robot], 1):
                next_loc, ori = self.apply_move(loc, ori, a)
                if next_loc != loc:
                    visits.setdefault((loc, robot), []).append((enter, move))
                    loc, enter = next_loc, move
                path.append((loc, ori))
            visits.setdefault((loc, robot), []).append((enter, "stays"))
            paths.append(path)

        # queues[cell] = (robot, enter move, leave move) in order of cell queue
        queues = {}
        for cell in {cell for cell, robot in visits}:
            queues[cell] = [(robot, *visits[cell, robot].pop(0)) for robot in self.cell_queue[cell]]
        return paths, queues

    def make_window_facts(self, paths, queues):
        facts = [f"#const w={self.max_moves_per_window}."]
        facts += [f"moves({robot},{len(path) - 1})." for robot, path in enumerate(paths)]
        for cell, queue in queues.items():
            facts += [f"visit({cell},{pos},{robot},{enter},{leave})." for pos, (robot, enter, leave) in enumerate(queue)]
        return "\n".join(facts)

    def process_new_plan(self, sync_time_limit: int, plan, staged_actions) -> list:
        # add new moves to queues like assignment 1
        if self.cell_queue_initialized:
            cell_queue.pyExecutor.next_command(self, 0)
        super().process_new_plan(sync_time_limit, plan, staged_actions)

        # clingo: moves that fit in window
        paths, queues = self.follow_paths(staged_actions)
        keep = {}
        for atom in self.solve(self.window_rules, self.make_window_facts(paths, queues)):
            robot, moves = atom.arguments
            keep[robot.number] = moves.number

        # drop other moves
        for robot in range(self.env.num_of_agents):
            del staged_actions[robot][keep[robot]:]
        for cell, queue in queues.items():
            self.cell_queue[cell] = [robot for robot, enter, leave in queue if enter <= keep[robot]]

        # where every robot is after its moves
        return [MAPF.State(path[keep[robot]][0], -1, path[keep[robot]][1]) for robot, path in enumerate(paths)]
