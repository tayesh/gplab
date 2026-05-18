import matplotlib.pyplot as plt
import numpy as np

cube = np.array([[0,0,0],[1,0,0],
                 [1,1,0],[0,1,0],
                 [0,0,1],[1,0,1],
                 [1,1,1],[0,1,1]])

edges = [(0,1),(1,2),(2,3),(3,0),
         (4,5),(5,6),(6,7),(7,4),
         (0,4),(1,5),(2,6),(3,7)]

def translate_object(points,tx,ty,tz):
    ones = np.ones((points.shape[0],1))
    homo_obj = np.hstack((points,ones))

    translate = np.array([[1,0,0,tx],[0,1,0,ty],[0,0,1,tz],[0,0,0,1]])

    result = np.dot(translate,homo_obj.T).T

    return result[:, :3]

tx,ty,tz = map(int,input("Enter points (tx ty tz): ").split())
translated_cube = translate_object(cube,tx,ty,tz)

fig = plt.figure(figsize=(10,8))
ax = fig.add_subplot(111,projection="3d")

for edge in edges:
    p1 = cube[edge[0]]
    p2 = cube[edge[1]]

    ax.plot([p1[0],p2[0]],
                  [p1[1],p2[1]],
                  [p1[2],p2[2]])

for edge in edges:
    p1 = translated_cube[edge[0]]
    p2 = translated_cube[edge[1]]

    ax.plot([p1[0], p2[0]],
             [p1[1], p2[1]],
             [p1[2], p2[2]])

ax.set_title("translation of object")
ax.set_xlabel("x-axis")
ax.set_ylabel("y-axis")
ax.set_zlabel("z-axis")
plt.show()