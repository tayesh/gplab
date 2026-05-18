import matplotlib.pyplot as plt
import numpy as np

cube = np.array([
    [0,0,0],[1,0,0],
    [1,1,0],[0,1,0],
    [0,0,1],[1,0,1],
    [1,1,1],[0,1,1]
])




edges = [(0,1),(1,2),(2,3),(3,0),
         (4,5),(5,6),(6,7),(7,4),
         (0,4),(1,5),(2,6),(3,7)]

def scaling_obj_fixed(points,sx,sy,sz,fx,fy,fz):
    ones = np.ones((points.shape[0],1))
    homo_obj = np.hstack((points,ones))

    translate1 = np.array([[1,0,0,-fx],
                           [0,1,0,-fy],
                           [0,0,1,-fz],
                           [0,0,0,1]])
    scale = np.array([[sx,0,0,0],
                      [0,sy,0,0],
                      [0,0,sz,0],
                      [0,0,0,1]])
    translate2 = np.array([[1,0,0,fx],
                           [0,1,0,fy],
                           [0,0,1,fz],
                           [0,0,0,1]])
    temp1 = np.dot(translate1,homo_obj.T)
    temp2 = np.dot(scale,temp1)
    result = np.dot(translate2,temp2).T

    return result[:, :3]

sx, sy, sz = map(float, input("Enter scaling (sx sy sz): ").split())
fx, fy, fz = map(float, input("Enter fixed point (fx fy fz): ").split())

scaled_cube = scaling_obj_fixed(cube,sx,sy,sz,fx,fy,fz)

fig = plt.figure(figsize=(10,8))
ax = fig.add_subplot(111,projection="3d")

for edge in edges:
    p1 = cube[edge[0]]
    p2 = cube[edge[1]]

    ax.plot([p1[0],p2[0]],
            [p1[1],p2[1]],
            [p1[2],p2[2]],)

for edge in edges:
    p1 = scaled_cube[edge[0]]
    p2 = scaled_cube[edge[1]]

    ax.plot([p1[0], p2[0]],
            [p1[1], p2[1]],
            [p1[2], p2[2]],)
ax.scatter(fx,fy,fz,color="red")
ax.text(fx,fy,fz,f"f({fx},{fy},{fz})")

ax.set_title("Scaling object about fixed point")
ax.set_xlabel("x-axis")
ax.set_ylabel("y-axis")
ax.set_zlabel("z-axis")
plt.show()





