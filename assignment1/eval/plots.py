"""
Makes one bar chart per factor and assignment1/eval/summary.csv from assignment1/eval/results.csv.
Run inside WSL from the repository root: python3 assignment1/eval/plots.py
"""
import os

import matplotlib.pyplot as plt
import pandas as pd

configs = ["naive", "scheduler", "executor", "both", "cpp_default"]
labels = ["naive", "our scheduler", "our executor", "both ours", "C++ default"]
colors = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]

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

results = pd.read_csv("assignment1/eval/results.csv", dtype={"value": str})

# the base runs (domain = random) also count as the base value of every other factor
base_runs = results[results.value == "random"]
for factor, value in base.items():
    rows = base_runs.copy()
    rows["factor"] = factor
    rows["value"] = value
    results = pd.concat([results, rows])

summary = results.groupby(["factor", "value", "config"]).agg(
    tasks_mean=("tasks", "mean"),
    tasks_std=("tasks", "std"),
    schedule_errors=("schedule_errors", "mean"),
    planner_errors=("planner_errors", "mean"),
    entry_timeouts=("entry_timeouts", "mean"),
).round(1)
summary.to_csv("assignment1/eval/summary.csv")

os.makedirs("assignment1/eval/figures", exist_ok=True)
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
    plt.savefig(f"assignment1/eval/figures/{factor}.png", dpi=200)
    plt.close()
