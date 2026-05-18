import matplotlib.pyplot as plt
import numpy as np

def scalling_2D_fixed():
    x, y = map(int, input("Enter point (x y): ").split())
    fx, fy = map(int, input("Enter fixed point (fx fy): ").split())
    sx, sy = map(int, input("Enter scaling factor (sx sy): ").split())

    point = np.array([[x],[y],[1]])

    translate1 = np.array([[1,0,-fx],[0,1,-fy],[0,0,1]])
    scale = np.array([[sx,0,0],[0,sy,0],[0,0,1]])
    translate2 = np.array([[1,0,fx],[0,1,fy],[0,0,1]])

    temp1 = np.dot(translate1,point)
    temp2 = np.dot(scale,temp1)
    result = np.dot(translate2,temp2)
    xnew, ynew = int(result[0][0]),int(result[1][0])

    plt.scatter(x,y,color="red")
    plt.text(x,y,f"p({x},{y})")

    plt.scatter(fx, fy, color="blue")
    plt.text(fx, fy, f"f({fx},{fy})")

    plt.scatter(xnew, ynew, color="green")
    plt.text(xnew, ynew, f"p'({xnew},{ynew})")

    plt.plot([fx,x,xnew],[fy,y,ynew])
    plt.title("Scaling about fixed point in 2d")
    plt.grid()
    plt.show()


def scalling_3D_fixed():
    x, y, z = map(int, input("Enter point (x y z): ").split())
    fx, fy, fz = map(int, input("Enter fixed point (fx fy fz): ").split())
    sx, sy, sz = map(float, input("Enter scaling factor (sx sy sz): ").split())

    point = np.array([[x], [y], [z], [1]])

    translate1 = np.array([[1, 0, 0, -fx], [0, 1, 0, -fy],[0, 0, 1, -fz],[0, 0, 0, 1]])
    scale = np.array([[sx, 0, 0, 0], [0, sy, 0, 0], [0, 0, sz, 0],[0, 0, 0, 1]])
    translate2 = np.array([[1, 0, 0, fx], [0, 1, 0, fy],[0, 0, 1, fz],[0, 0, 0, 1]])

    temp1 = np.dot(translate1, point)
    temp2 = np.dot(scale, temp1)
    result = np.dot(translate2, temp2)
    xnew, ynew, znew = int(result[0][0]), int(result[1][0]), int(result[2][0])

    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection="3d")

    ax.scatter(x, y, z, color="red")
    ax.text(x, y, z, f"p({x},{y},{z})")

    ax.scatter(fx, fy, fz, color="blue")
    ax.text(fx, fy, fz, f"f({fx},{fy},{fz})")

    ax.scatter(xnew, ynew,znew, color="green")
    ax.text(xnew, ynew,znew, f"p'({xnew},{ynew},{znew})")

    ax.plot([fx, x, xnew], [fy, y, ynew],[fz,z,znew])
    ax.set_title("Scaing about fixed point in 3d")
    plt.show()

choice = input("Enter dimension: ").strip()

if choice == "2":
    scalling_2D_fixed()
else:
    scalling_3D_fixed()





