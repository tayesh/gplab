import numpy as np
import matplotlib.pyplot as plt

def scalling_2d():
    x,y = map(int, input("Enter point (x y): ").split())
    sx,sy = map(int, input("Enter scalling factor (sx sy): ").split())

    point = np.array([[x],[y],[1]])
    scalling = np.array([[sx,0,0],[0,sy,0],[0,0,1]])

    result = np.dot(scalling,point)
    xnew,ynew = int(result[0][0]),int(result[1][0])

    plt.scatter(x, y, color="red")
    plt.text(x, y, f"({x},{y})")

    plt.scatter(xnew,ynew, color="red")
    plt.text(xnew,ynew,f"({xnew},{ynew})")

    plt.plot([x,xnew],[y,ynew])
    plt.title("2D scalling")
    plt.grid()
    plt.show()


def scalling_3d():
    x, y, z = map(int, input("Enter point (x y z): ").split())
    sx, sy, sz = map(int, input("Enter scalling factor (sx sy sz): ").split())

    point = np.array([[x], [y], [z], [1]])
    scalling = np.array([[sx, 0, 0, 0],
                         [0, sy, 0, 0],
                         [0, 0, sz, 0],
                         [0, 0, 0, 1]])

    result = np.dot(scalling, point)
    xnew, ynew, znew = int(result[0][0]),int(result[1][0]),int(result[2][0])

    fig = plt.figure(figsize=(8,6))
    ax = fig.add_subplot(111,projection="3d")

    ax.scatter(x, y,z,color="red")
    ax.text(x, y,z,f"({x},{y},{z})")

    ax.scatter(xnew, ynew,znew,color="red")
    ax.text(xnew, ynew,znew,f"({xnew},{ynew},{znew})")

    ax.plot([x, xnew], [y, ynew],[z,znew])
    ax.set_title("3D scalling")
    plt.grid()
    plt.show()

choice = input("Enter dimension: ").strip()
if choice == "2":
    scalling_2d()
else:
    scalling_3d()

