import math
import matplotlib.pyplot as plt

x = 4
y = 3
z = 2

R = math.sqrt(x*x + y*y + z*z)
azimuth = math.atan2(y, x)
horizontal = math.sqrt(x*x + y*y)
elevation = math.atan2(z, horizontal)

#fig = plt.figure()
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection="3d")

# Origo till punkten
ax.plot([0, x], [0, y], [0, z], linewidth=3, label="Range")

# Projektion ner till xy-planet
ax.plot([0, x], [0, y], [0, 0], linestyle="--", label="Projektion i xy-planet")

# Vertikal höjd
ax.plot([x, x], [y, y], [0, z], linestyle="--", label="z / höjd")

# Punkt
ax.scatter(x, y, z, s=80)
ax.text(x, y, z, f" Punkt ({x}, {y}, {z})")

ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")

ax.set_title(
    f"R={R:.2f}, azimuth={math.degrees(azimuth):.2f}°, elevation={math.degrees(elevation):.2f}°"
)

ax.legend()
plt.show()

print(f"X: {x:.2f} m, Y: {y:.2f} m, Z: {z:.2f} m")