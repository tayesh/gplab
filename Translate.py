import matplotlib.pyplot as plt
import numpy as np

def translation_2D():
    x, y = map(int, input("Enter point (x y):").split())
    tx, ty = map(int, input("Enter translation factor (tx ty): ").split())

    point = np.array([[x],[y],[1]])
    translate = np.array([[1,0,tx],[0,1,ty],[0,0,1]])

    result = np.dot(translate,point)
    xnew, ynew = int(result[0][0]),int(result[1][0])

    plt.scatter(x,y,color="red")
    plt.text(x,y,f"p({x},{y})")

    plt.scatter(xnew, ynew, color="blue")
    plt.text(xnew, ynew, f"p'({xnew},{ynew})")

    plt.plot([x,xnew],[y,ynew])
    plt.title("2D translation")
    plt.grid()
    plt.show()

def translation_3D():
    x,y,z = map(int, input("Enter point (x y z): ").split())
    tx,ty,tz = map(int, input("Enter translation factor (tx ty tz): ").split())

    point = np.array([[x],[y],[z],[1]])
    translate = np.array([[1,0,0,tx],[0,1,0,ty],[0,0,1,tz],[0,0,0,1]])

    result = np.dot(translate,point)
    xnew, ynew, znew = int(result[0][0]),int(result[1][0]),int(result[2][0])

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")

    ax.scatter(x, y, z, color="red")
    ax.text(x, y, z, f"p({x},{y},{z})")

    ax.scatter(xnew, ynew, znew, color="blue")
    ax.text(xnew,ynew,znew,f"p'({xnew},{ynew},{znew})")

    ax.plot([x,xnew],[y,ynew],[z,znew])
    ax.set_title("3D Translation")
    plt.grid()
    plt.show()

choice = input("Enter dimension: ").strip()

if choice == "2":
    translation_2D()
else:
    translation_3D()






