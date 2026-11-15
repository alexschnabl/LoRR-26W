"""
always_go.py — stage one window, predict from the real position, always GO.
"""
import MAPF
import random

MAX_STAGED = 10
DELTA = {0: 1, 1: None, 2: -1, 3: None}  # filled in initialize


class pyExecutor:
    def __init__(self):
        self.env = None

    def initialize(self, preprocess_time_limit: int):
        DELTA[1] = self.env.cols
        DELTA[3] = -self.env.cols
        
        self.max_moves_per_window = self.env.min_planner_communication_time //  (self.env.action_time * self.env.max_counter)

    def process_new_plan(self, sync_time_limit: int, plan, staged_actions) -> list:
        for i in range(len(plan.actions)):
            for a in range(min(self.max_moves_per_window, len(plan.actions[i]))):
                staged_actions[i].append(plan.actions[i][a])

        # Propagate terminal state from current location through staged actions
        predicted = []
        cols = self.env.cols
        rows = self.env.rows
        env_map = self.env.map
        for i in range(self.env.num_of_agents):
            loc = self.env.system_states[i].location
            ori = self.env.system_states[i].orientation
            for a in staged_actions[i]:
                if a == MAPF.Action.FW:
                    nxt = loc + DELTA[ori]
                    nr, nc = divmod(nxt, cols)
                    if 0 <= nr < rows and 0 <= nc < cols and env_map[nxt] == 0:
                        loc = nxt
                elif a == MAPF.Action.CR:
                    ori = (ori + 1) % 4
                elif a == MAPF.Action.CCR:
                    ori = (ori + 3) % 4
            predicted.append(MAPF.State(loc, -1, ori))
        return predicted

    def next_command(self, exec_time_limit: int) -> list:
        return [
            MAPF.ExecutionCommand.GO
            for _ in range(self.env.num_of_agents)
        ]
