"""
Runs the Assignment 1 evaluation and writes assignment1/eval/results.csv.
Run inside WSL from the repository root: python3 assignment1/eval/run_eval.py
"""
import json
import os
import subprocess
from multiprocessing import Pool

configs = {
    "naive":       ["--scheduler", "ex1/naive",     "--executor", "ex2/naive"],
    "scheduler":   ["--scheduler", "ex1/hungarian", "--executor", "ex2/naive"],
    "executor":    ["--scheduler", "ex1/naive",     "--executor", "ex2/cell_queue"],
    "both":        ["--scheduler", "ex1/hungarian", "--executor", "ex2/cell_queue"],
    "cpp_default": [],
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
    name = f"{factor}_{value}_{config}_{seed}"
    instance = make_instance(factor, value, seed, name)
    plan_time = value if factor == "plan_time" else 1000

    subprocess.run(["bash", "assignment1/run.sh", *configs[config],
                    "-i", instance, "-o", f"RunOutput/eval/{name}.json",
                    "-s", "1000", "-t", str(plan_time), "-c", "3", "-d", "3"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(instance)

    result = json.load(open(f"RunOutput/eval/{name}.json"))
    print(name, result["numTaskFinished"])
    return [factor, value, config, seed, result["numTaskFinished"], result["numScheduleErrors"],
            result["numPlannerErrors"], result["numEntryTimeouts"]]


jobs = []
for factor, value in settings:
    for config in configs:
        for seed in seeds:
            jobs.append((factor, value, config, seed))

with Pool(16) as pool:
    results = pool.map(run, jobs)

with open("assignment1/eval/results.csv", "w") as f:
    f.write("factor,value,config,seed,tasks,schedule_errors,planner_errors,entry_timeouts\n")
    for row in results:
        f.write(",".join(str(x) for x in row) + "\n")
