import numpy as np
import matplotlib.pyplot as plt

cube = np.array([
    [0,0,0],[1,0,0],
    [1,1,0],[0,1,0],
    [0,0,1],[1,0,1],
    [1,1,1],[0,1,1]
])

edges = [(0,1),(1,2),(2,3),(3,0),
         (4,5),(5,6),(6,7),(7,4),
         (0,4),(1,5),(2,6),(3,7)]

def rotation_object(points,theta):
    theta_rad = np.radians(theta)
    ones = np.ones((points.shape[0],1))
    homo_object = np.hstack((points,ones))

    Rz = np.array([[np.cos(theta_rad),-np.sin(theta_rad),0,0],
                   [np.sin(theta_rad),np.cos(theta_rad),0,0],
                   [0,0,1,0],
                   [0,0,0,1]])
    result = np.dot(Rz,homo_object.T).T
    return result[:,:3]

theta = float(input("Enter rotation angle: "))
rotated_cube = rotation_object(cube,theta)

fig = plt.figure(figsize=(10,8))
ax = fig.add_subplot(111,projection="3d")

for edge in edges:
    p1 = cube[edge[0]]
    p2 = cube[edge[1]]

    ax.plot([p1[0],p2[0]],
            [p1[1],p2[1]],
            [p1[2],p2[2]])

for edge in edges:
    p1 = rotated_cube[edge[0]]
    p2 = rotated_cube[edge[1]]
    ax.plot([p1[0], p2[0]],
            [p1[1], p2[1]],
            [p1[2], p2[2]])

ax.set_title("Rotation of object")
ax.set_xlabel("x-axis")
ax.set_ylabel("y-axis")
ax.set_zlabel("z-axis")
plt.show()



