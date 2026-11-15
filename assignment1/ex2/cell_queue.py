"""
cell_queue.py — queue of robots per cell; GO only for the robot whose turn it is.
"""
import MAPF

DELTA = {0: 1, 1: None, 2: -1, 3: None}  # filled in initialize


class pyExecutor:
    def __init__(self):
        self.env = None

    def initialize(self, preprocess_time_limit: int):
        DELTA[1] = self.env.cols
        DELTA[3] = -self.env.cols

        self.max_moves_per_window = self.env.min_planner_communication_time // (self.env.action_time * self.env.max_counter)

        self.cell_queue = {}
        self.cell_queue_initialized = False
        self.prev_loc = []

    def apply_move(self, prev_loc, prev_ori, a):
        next_loc, next_ori = prev_loc, prev_ori
        if a == MAPF.Action.FW:
            ahead = prev_loc + DELTA[prev_ori]
            nr, nc = divmod(ahead, self.env.cols)
            if 0 <= nr < self.env.rows and 0 <= nc < self.env.cols and self.env.map[ahead] == 0:
                next_loc = ahead
        elif a == MAPF.Action.CR:
            next_ori = (prev_ori + 1) % 4
        elif a == MAPF.Action.CCR:
            next_ori = (prev_ori + 3) % 4
        return next_loc, next_ori

    def process_new_plan(self, sync_time_limit: int, plan, staged_actions) -> list:
        num_robots = self.env.num_of_agents

        if not self.cell_queue_initialized:
            self.cell_queue_initialized = True
            for robot in range(num_robots):
                cell = self.env.system_states[robot].location
                self.cell_queue[cell] = [robot]
                self.prev_loc.append(cell)

        # where each robot will be after the moves already in its queue
        next_loc = []
        next_ori = []
        for robot in range(num_robots):
            robot_loc = self.env.system_states[robot].location
            robot_ori = self.env.system_states[robot].orientation
            for a in staged_actions[robot]:
                robot_loc, robot_ori = self.apply_move(robot_loc, robot_ori, a)
            next_loc.append(robot_loc)
            next_ori.append(robot_ori)

        # step by step, robot by robot: queue the new moves and the cells they enter
        for move in range(self.max_moves_per_window):
            for robot in range(num_robots):
                if move >= len(plan.actions[robot]):
                    continue
                if len(staged_actions[robot]) >= self.max_moves_per_window:
                    continue
                a = plan.actions[robot][move]
                if a == MAPF.Action.W or a == MAPF.Action.NA:
                    continue

                staged_actions[robot].append(a)
                robot_loc, next_ori[robot] = self.apply_move(next_loc[robot], next_ori[robot], a)
                if robot_loc != next_loc[robot]:
                    self.cell_queue.setdefault(robot_loc, []).append(robot)
                    next_loc[robot] = robot_loc

        return [MAPF.State(next_loc[robot], -1, next_ori[robot]) for robot in range(num_robots)]

    def next_command(self, exec_time_limit: int) -> list:
        states = self.env.system_states
        num_robots = self.env.num_of_agents

        # robots that left a cell are removed from that cell's queue
        for robot in range(num_robots):
            curr_loc = states[robot].location
            if curr_loc != self.prev_loc[robot]:
                queue = self.cell_queue.get(self.prev_loc[robot], [])
                if robot in queue:
                    queue.remove(robot)
                self.prev_loc[robot] = curr_loc

        commands = []
        for robot in range(num_robots):
            staged = self.env.staged_actions[robot]
            if len(staged) == 0:
                commands.append(MAPF.ExecutionCommand.STOP)
            elif staged[0] != MAPF.Action.FW:
                commands.append(MAPF.ExecutionCommand.GO)
            else:
                target = states[robot].location + DELTA[states[robot].orientation]
                queue = self.cell_queue.get(target, [])
                if not queue or queue[0] == robot:
                    commands.append(MAPF.ExecutionCommand.GO)
                else:
                    commands.append(MAPF.ExecutionCommand.STOP)
        return commands
