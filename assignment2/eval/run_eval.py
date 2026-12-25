"""
Runs the assignment 2 evaluation and writes assignment2/eval/results.csv.
Same settings as assignment1/eval/run_eval.py, its results are the baseline.
Run inside WSL from the repository root: python3 assignment2/eval/run_eval.py
"""
import json
import os
import subprocess
from multiprocessing import Pool

configs = {
    "scheduler": ["--scheduler", "scheduler/03_swapping", "--executor", "ex2/cell_queue"],
    "executor":  ["--scheduler", "ex1/hungarian",         "--executor", "executor/02_window"],
    "both":      ["--scheduler", "scheduler/03_swapping", "--executor", "executor/02_window"],
}

settings = [
    ("domain", "maze"),
    ("domain", "room"),
    ("domain", "random"),
    ("team_size", 100),
    ("team_size", 200),
    ("tasks_reveal", 1.0),
    ("tasks_reveal", 3.0),
    ("agent_counter", 1),
    ("agent_counter", 10),
    ("p_delay", 0.0),
    ("p_delay", 0.1),
    ("plan_time", 500),
    ("plan_time", 2000),
]

seeds = [0, 1, 2, 3, 4]


def make_instance(factor, value, seed, name):
    if value == "maze":
        path = "Start-Kit/example_problems/maze.domain/maze-example_40.json"
    elif value == "room":
        path = "Start-Kit/example_problems/room.domain/room-example_150.json"
    else:
        path = "Start-Kit/example_problems/random.domain/random-example_400.json"

    instance = json.load(open(path))
    instance["delayConfig"]["seed"] = seed
    if factor == "team_size":
        instance["teamSize"] = value
    if factor == "tasks_reveal":
        instance["numTasksReveal"] = value
    if factor == "agent_counter":
        instance["agentCounter"] = value
    if factor == "p_delay":
        instance["delayConfig"]["pDelay"] = value

    # next to the original, so its map, agent and task paths still work
    new_path = path.replace(".json", f"_{name}.json")
    json.dump(instance, open(new_path, "w"))
    return new_path


def run(job):
    factor, value, config, seed = job
    name = f"a2_{factor}_{value}_{config}_{seed}"
    instance = make_instance(factor, value, seed, name)
    plan_time = value if factor == "plan_time" else 1000

    subprocess.run(["bash", "assignment2/run.sh", *configs[config],
                    "-i", instance, "-o", f"RunOutput/eval/{name}.json",
                    "-s", "1000", "-t", str(plan_time), "-c", "3", "-d", "3"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(instance)

    result = json.load(open(f"RunOutput/eval/{name}.json"))
    print(name, result["numTaskFinished"], flush=True)
    return [factor, value, config, seed, result["numTaskFinished"], result["numScheduleErrors"],
            result["numPlannerErrors"], result["numEntryTimeouts"]]


if __name__ == "__main__":
    os.makedirs("RunOutput/eval", exist_ok=True)
    jobs = [(factor, value, config, seed) for factor, value in settings for config in configs for seed in seeds]
    with Pool(8) as pool:
        results = pool.map(run, jobs, chunksize=1)

    with open("assignment2/eval/results.csv", "w") as f:
        f.write("factor,value,config,seed,tasks,schedule_errors,planner_errors,entry_timeouts\n")
        for row in results:
            f.write(",".join(str(x) for x in row) + "\n")
