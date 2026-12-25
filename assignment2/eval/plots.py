"""
Makes one bar chart per factor and assignment2/eval/summary.csv from the results of assignment 1 and 2.
Run inside WSL from the repository root: python3 assignment2/eval/plots.py
"""
import os

import matplotlib.pyplot as plt
import pandas as pd

configs = ["cpp_default", "assignment1", "executor", "scheduler", "both"]
labels = ["C++ default", "assignment 1", "new executor", "new scheduler", "both new"]
colors = ["#ee7fac", "#f2a600", "#00b894", "#f47230", "#257de0"]

titles = {
    "domain": "Map",
    "team_size": "Team size (robots)",
    "tasks_reveal": "numTasksReveal",
    "agent_counter": "agentCounter (ticks per move)",
    "p_delay": "pDelay",
    "plan_time": "Planning time -t (ms)",
}

# value of each factor in the base setting (random map, 400 robots)
base = {"team_size": "400", "tasks_reveal": "1.5", "agent_counter": "3", "p_delay": "0.01", "plan_time": "1000"}

# best of assignment 1 and C++ default come from the assignment 1 evaluation
old = pd.read_csv("assignment1/eval/results.csv", dtype={"value": str})
old = old[old.config.isin(["both", "cpp_default"])].replace({"config": {"both": "assignment1"}})
new = pd.read_csv("assignment2/eval/results.csv", dtype={"value": str})
results = pd.concat([old, new])

# the base runs (domain = random) also count as the base value of every other factor
base_runs = results[results.value == "random"]
for factor, value in base.items():
    results = pd.concat([results, base_runs.assign(factor=factor, value=value)])

summary = results.groupby(["factor", "value", "config"]).agg(
    tasks_mean=("tasks", "mean"),
    tasks_std=("tasks", "std"),
    schedule_errors=("schedule_errors", "mean"),
    planner_errors=("planner_errors", "mean"),
    entry_timeouts=("entry_timeouts", "mean"),
).round(1)
summary.to_csv("assignment2/eval/summary.csv")

os.makedirs("assignment2/eval/figures", exist_ok=True)
for factor, title in titles.items():
    data = summary.loc[factor]
    values = list(data.index.get_level_values("value").unique())
    if factor != "domain":
        values = sorted(values, key=float)

    plt.figure(figsize=(3.6, 2.5))
    for i, config in enumerate(configs):
        means = [data.loc[(value, config), "tasks_mean"] for value in values]
        stds = [data.loc[(value, config), "tasks_std"] for value in values]
        positions = [x + (i - 2) * 0.16 for x in range(len(values))]
        plt.bar(positions, means, width=0.15, yerr=stds, capsize=2, color=colors[i], label=labels[i])

    plt.xticks(range(len(values)), values)
    plt.xlabel(title)
    plt.ylabel("Completed tasks")
    plt.legend(frameon=False, fontsize=6, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    plt.grid(axis="y", alpha=0.3)
    plt.gca().spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    plt.savefig(f"assignment2/eval/figures/{factor}.png", dpi=200)
    plt.close()
