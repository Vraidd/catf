import re
import matplotlib.pyplot as plt

# Parse coordinates from sus.txt and plot them
coords_x = []
coords_y = []

with open("sus.txt", "r") as f:
    for line in f:
        match = re.search(
            r"G0 X([-+]?\d*\.?\d+(?:[eE][-+]?\d+)?) Y([-+]?\d*\.?\d+(?:[eE][-+]?\d+)?)",
            line,
        )
        if match:
            x = float(match.group(1))
            y = float(match.group(2))
            coords_x.append(x)
            coords_y.append(y)

plt.figure(figsize=(8, 6))
plt.scatter(coords_x, coords_y, s=10, color="blue")
plt.title("Coordinates from sus.txt")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.savefig("sus_coords_plot.png")
print("Plot saved as sus_coords_plot.png")
