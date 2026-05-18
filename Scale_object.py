import matplotlib.pyplot as plt
import numpy as np

cube = np.array([[0,0,0],[1,0,0],
                [1,1,0],[0,1,0],
                [0,0,1],[1,0,1],
                [1,1,1],[0,1,1]
])

edges = [(0,1),(1,2),(2,3),(3,0),
         (4,5),(5,6),(6,7),(7,4),
         (0,4),(1,5),(2,6),(3,7)]

def scale_object(points, sx, sy, sz):
    ones = np.ones((points.shape[0], 1))
    homo_obj = np.hstack((points, ones))

    scale = np.array([[sx, 0,  0,  0],
                      [0, sy,  0,  0],
                      [0,  0, sz,  0],
                      [0,  0,  0,  1]])

    result = np.dot(scale, homo_obj.T).T
    return result[:, :3]

sx, sy, sz = map(float, input("Enter scaling (sx sy sz): ").split())
scaled_cube = scale_object(cube, sx, sy, sz)

fig = plt.figure(figsize=(10,8))
ax = fig.add_subplot(111, projection="3d")

for edge in edges:
    p1 = cube[edge[0]]
    p2 = cube[edge[1]]
    ax.plot([p1[0], p2[0]],
                  [p1[1], p2[1]],
                  [p1[2], p2[2]])

for edge in edges:
    p1 = scaled_cube[edge[0]]
    p2 = scaled_cube[edge[1]]
    ax.plot([p1[0], p2[0]],
                  [p1[1], p2[1]],
                  [p1[2], p2[2]])

ax.set_title("3D Scaling of Object")
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.set_zlabel("Z-axis")

plt.show()