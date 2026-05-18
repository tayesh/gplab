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

def rotation_fixed_point(points, theta, xf, yf, zf):

    theta_rad = np.radians(theta)

    # Homogeneous coordinates
    ones = np.ones((points.shape[0],1))
    homo_object = np.hstack((points, ones))

    # Translate fixed point to origin
    T1 = np.array([
        [1,0,0,-xf],
        [0,1,0,-yf],
        [0,0,1,-zf],
        [0,0,0,1]
    ])

    # Rotation about Z-axis
    Rz = np.array([
        [np.cos(theta_rad), -np.sin(theta_rad),0,0],
        [np.sin(theta_rad),  np.cos(theta_rad),0,0],
        [0,0,1,0],
        [0,0,0,1]
    ])

    # Translate back
    T2 = np.array([
        [1,0,0,xf],
        [0,1,0,yf],
        [0,0,1,zf],
        [0,0,0,1]
    ])

    # Composite Transformation
    temp1 = np.dot(T1, homo_object.T)
    temp2 = np.dot(Rz, temp1)
    result = np.dot(T2, temp2).T

    return result[:,:3]

# Input
theta = float(input("Enter rotation angle: "))
xf, yf, zf = map(float, input("Enter fixed point (xf yf zf): ").split())

rotated_cube = rotation_fixed_point(cube, theta, xf, yf, zf)

# Plot
fig = plt.figure(figsize=(10,8))
ax = fig.add_subplot(111, projection="3d")

# Original Cube
for edge in edges:
    p1 = cube[edge[0]]
    p2 = cube[edge[1]]

    ax.plot([p1[0],p2[0]],
            [p1[1],p2[1]],
            [p1[2],p2[2]])

# Rotated Cube
for edge in edges:
    p1 = rotated_cube[edge[0]]
    p2 = rotated_cube[edge[1]]

    ax.plot([p1[0],p2[0]],
            [p1[1],p2[1]],
            [p1[2],p2[2]])

# Fixed Point
ax.scatter(xf, yf, zf, color="red")
ax.text(xf, yf, zf, f"F({xf},{yf},{zf})")

ax.set_title("Rotation about Fixed Point")
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.set_zlabel("Z-axis")

plt.show()