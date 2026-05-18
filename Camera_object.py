import numpy as np
import matplotlib.pyplot as plt

cube = np.array([
    [0,0,0],[1,0,0],
    [1,1,0],[0,1,0],
    [0,0,1],[1,0,1],
    [1,1,1],[0,1,1]
])

edges = [
    (0,1),(1,2),(2,3),(3,0),
    (4,5),(5,6),(6,7),(7,4),
    (0,4),(1,5),(2,6),(3,7)
]

fx, fy = 800, 800
cx, cy = 320, 240

C = np.array([1,1,2])

theta = np.radians(30)
Rz = np.array([
    [np.cos(theta), -np.sin(theta), 0],
    [np.sin(theta),  np.cos(theta), 0],
    [0,0,1]
])

def project_point(p):
    pc = np.dot(Rz, (p - C))

    X, Y, Z = pc

    x = X / Z
    y = Y / Z

    u = fx * x + cx
    v = fy * y + cy

    return u, v

projected = []
for p in cube:
    projected.append(project_point(p))

projected = np.array(projected)
print(projected)

fig = plt.figure(figsize=(12,6))

ax1 = fig.add_subplot(121, projection="3d")
for e in edges:
    p1, p2 = cube[e[0]], cube[e[1]]
    ax1.plot([p1[0],p2[0]],
             [p1[1],p2[1]],
             [p1[2],p2[2]])

ax1.set_title("3D Cube")

ax2 = fig.add_subplot(122)
for e in edges:
    p1, p2 = projected[e[0]], projected[e[1]]
    ax2.plot([p1[0],p2[0]],
             [p1[1],p2[1]])

ax2.scatter(cx, cy, color="red")
ax2.text(cx, cy, "Principal Point")

ax2.set_title("Camera Projection (2D)")

plt.show()