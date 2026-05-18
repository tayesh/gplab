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

def oblique_projection(points, theta, l):
    theta_rad = np.radians(theta)
    ones = np.ones((points.shape[0], 1))
    homo_obj = np.hstack((points, ones))

    # Projection matrix
    projection = np.array([
        [1, 0, l*np.cos(theta_rad), 0],
        [0, 1, l*np.sin(theta_rad), 0],
        [0, 0, 0,                   0],
        [0, 0, 0,                   1]
    ])

    result = np.dot(projection, homo_obj.T).T
    return result[:, :2]

theta = float(input("Enter projection angle (degree): "))
l = float(input("Enter value of l: "))
projected_cube = oblique_projection(cube, theta, l)


fig = plt.figure(figsize=(10,6))
ax1 = fig.add_subplot(121, projection="3d")

for edge in edges:
    p1 = cube[edge[0]]
    p2 = cube[edge[1]]
    ax1.plot([p1[0],p2[0]], 
             [p1[1],p2[1]],
             [p1[2],p2[2]])

ax2 = fig.add_subplot(122)
for edge in edges:
    p1, p2 = projected_cube[edge[0]], projected_cube[edge[1]]
    ax2.plot([p1[0],p2[0]],
             [p1[1],p2[1]])

ax2.set_title("Oblique Projection (Function)")
plt.tight_layout()
plt.show()