import json
from urllib.request import urlopen

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# StatsBomb's event data for Alavés 1–1 Barcelona
url = "https://raw.githubusercontent.com/hudl/open-data/master/data/events/3773386.json"

with urlopen(url) as response:
    events = json.load(response)

shots = [
    event for event in events
    if event["type"]["name"] == "Shot"
    and event["team"]["name"] == "Barcelona"
]

fig, ax = plt.subplots(figsize=(12, 8))

# StatsBomb pitch coordinates: 120 long × 80 wide
ax.add_patch(Rectangle((0, 0), 120, 80, fill=False, linewidth=2))
ax.plot([60, 60], [0, 80], color="black")
ax.add_patch(Rectangle((102, 18), 18, 44, fill=False))
ax.add_patch(Rectangle((114, 30), 6, 20, fill=False))

for event in shots:
    x, y = event["location"]
    is_goal = event["shot"]["outcome"]["name"] == "Goal"
    ax.scatter(
        x, y,
        color="green" if is_goal else "red",
        s=110,
        edgecolor="black",
        zorder=3,
    )

ax.set_xlim(0, 120)
ax.set_ylim(80, 0)
ax.set_aspect("equal")
ax.set_title(f"Barcelona shot locations vs Alavés — {len(shots)} shots")
ax.set_xlabel("Attacking direction →")
ax.set_xticks([])
ax.set_yticks([])

plt.savefig("barcelona_shots.png", dpi=200, bbox_inches="tight")
plt.show()