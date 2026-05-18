import numpy as np
import matplotlib.pyplot as plt

def rotation_2d():
    x, y = map(int, input("Enter point (x y):").split())
    theta = float(input("Enter rotation angle in degree: "))
    theta_rad = np.radians(theta)

    point = np.array([[x],[y],[1]])
    rotation = np.array([[np.cos(theta_rad),-np.sin(theta_rad),0],
                         [np.sin(theta_rad),np.cos(theta_rad),0],
                         [0,0,1]])

    result = np.dot(rotation,point)
    xnew, ynew = result[0][0], result[1][0]

    plt.scatter(x, y, color="red")
    plt.text(x, y, f"({x},{y})")

    plt.scatter(xnew, ynew, color="blue")
    plt.text(xnew, ynew, f"({xnew:.2f},{ynew:.2f})")

    plt.plot([x, xnew], [y, ynew])
    plt.title("2D Rotation")
    plt.grid()
    plt.show()

def rotation_3d():
    x, y, z = map(int, input("Enter point (x y z):").split())
    theta = float(input("Enter rotation angle in degree: "))
    theta_rad = np.radians(theta)

    point = np.array([[x],[y], [z], [1]])
    rotation = np.array([[np.cos(theta_rad),-np.sin(theta_rad),0, 0],
                         [np.sin(theta_rad),np.cos(theta_rad),0, 0],
                         [0,0,1,0],
                         [0,0,0,1]])

    result = np.dot(rotation,point)
    xnew, ynew, znew = result[0][0], result[1][0], result[2][0]

    fig = plt.figure(figsize=(8,6))
    ax = fig.add_subplot(111, projection='3d')

    ax.scatter(x, y, z, color="red")
    ax.text(x, y,z, f"({x},{y},{z})")

    ax.scatter(xnew, ynew,znew, color="blue")
    ax.text(xnew, ynew,znew,f"({xnew:.2f},{ynew:.2f},{znew:.2f})")

    ax.plot([x, xnew], [y, ynew],[z,znew])

    ax.set_title("3D Rotation about z-axis")
    plt.grid()
    plt.show()

choice = input("Enter dimension (2d/3d): ").strip()

if choice == "2":
    rotation_2d()
else:
    rotation_3d()