import matplotlib.pyplot as plt
import numpy as np

# 1. Generate simulated galaxy data (Distance vs Velocity)
np.random.seed(42)
num_galaxies = 15

# Distances in Megaparsecs (Mpc)
distances = np.random.uniform(10, 500, num_galaxies)
# Velocities in km/s (Hubble Constant ~70 km/s/Mpc + random cosmic noise)
velocities = 70 * distances + np.random.normal(0, 3000, num_galaxies)

# Convert to list format for the sorting algorithm
dist_list = list(distances)
vel_list = list(velocities)

# Keep a copy of the unsorted lists for the initial plot
raw_distances = list(dist_list)
raw_velocities = list(vel_list)

# 2. Bubble Sort Algorithm
# Sorts galaxies by distance (X-axis) from closest to farthest
n = len(dist_list)
for i in range(n):
    for j in range(0, n - i - 1):
        # Compare adjacent galaxy distances
        if dist_list[j] > dist_list[j + 1]:
            # Swap distances
            dist_list[j], dist_list[j + 1] = dist_list[j + 1], dist_list[j]
            # Swap velocities simultaneously to preserve data integrity
            vel_list[j], vel_list[j + 1] = vel_list[j + 1], vel_list[j]

# 3. Plotting the Graphs
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Graph 1: Unsorted Data (Sequential lines reveal mixing)
ax1.scatter(raw_distances, raw_velocities, color='crimson', zorder=3, s=50)
ax1.plot(raw_distances, raw_velocities, color='gray', linestyle='--', alpha=0.5)
ax1.set_title("1. Unsorted Cosmic Data (Scattered Connections)")
ax1.set_xlabel("Distance (Mpc)")
ax1.set_ylabel("Recession Velocity (km/s)")
ax1.grid(True, linestyle=':', alpha=0.6)

# Graph 2: Sorted Data (Sequential lines reveal clean expansion)
ax2.scatter(dist_list, vel_list, color='darkblue', zorder=3, s=50)
ax2.plot(dist_list, vel_list, color='royalblue', linestyle='-', linewidth=2)
ax2.set_title("2. Bubble-Sorted Data (Linear Hubble Expansion Line)")
ax2.set_xlabel("Distance (Mpc)")
ax2.set_ylabel("Recession Velocity (km/s)")
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig("hubble_bubble_sort.png", dpi=300)
plt.show()

print("Sorting completed successfully. Graph saved as 'hubble_bubble_sort.png'.")
