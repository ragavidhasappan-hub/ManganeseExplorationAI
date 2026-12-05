import os
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

output = "outputs/maps"
os.makedirs(output, exist_ok=True)

west, south = 85.1833, 21.0167
east, north = 86.3667, 22.1667

fig, ax = plt.subplots(figsize=(9, 7))

rect = Rectangle(
    (west, south),
    east - west,
    north - south,
    linewidth=2,
    edgecolor="red",
    facecolor="orange",
    alpha=0.25
)

ax.add_patch(rect)

center_lon = (west + east) / 2
center_lat = (south + north) / 2

ax.scatter(center_lon, center_lat, marker="o", s=70, label="Approximate center")

ax.set_xlim(west - 0.2, east + 0.2)
ax.set_ylim(south - 0.2, north + 0.2)

ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.set_title("Approximate Study Area - Keonjhar, Odisha, India")
ax.grid(True, alpha=0.3)
ax.legend()

plt.tight_layout()
plt.savefig(os.path.join(output, "study_area_map.png"), dpi=200)
plt.close()

print("OFFLINE STUDY AREA MAP CREATED!")
print("Saved at: outputs/maps/study_area_map.png")
