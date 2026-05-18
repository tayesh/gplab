import numpy as np
import matplotlib.pyplot as plt

def rotation_2d_fixed():
    x, y = map(int, input("Enter point (x y): ").split())
    fx, fy = map(int, input("Enter fixed point (fx fy): ").split())
    theta = float(input("Enter rotation angle: "))
    theta_rad = np.radians(theta)

    point = np.array([[x],[y],[1]])

    translate1 = np.array([[1,0,-fx],[0,1,-fy],[0,0,1]])

    Rz = np.array([
        [np.cos(theta_rad), -np.sin(theta_rad), 0],
        [np.sin(theta_rad),  np.cos(theta_rad), 0],
        [0,0,1]
    ])

    translate2 = np.array([[1,0,fx],[0,1,fy],[0,0,1]])

    temp1 = np.dot(translate1, point)
    temp2 = np.dot(Rz, temp1)
    result = np.dot(translate2, temp2)

    xnew, ynew = result[0][0], result[1][0]

    plt.scatter(x, y, color="red")
    plt.text(x, y, f"P({x},{y})")

    plt.scatter(fx, fy, color="green")
    plt.text(fx, fy, f"F({fx},{fy})")

    plt.scatter(xnew, ynew, color="blue")
    plt.text(xnew, ynew, f"P'({xnew:.2f},{ynew:.2f})")

    plt.plot([fx, x], [fy, y])
    plt.plot([fx, xnew], [fy, ynew])

    plt.title("2D Rotation about Fixed Point")
    plt.grid()
    plt.show()

def rotation_3d_fixed():
    x, y, z = map(int, input("Enter point (x y z): ").split())
    fx, fy, fz = map(int, input("Enter fixed point (fx fy fz): ").split())

    theta = float(input("Enter rotation angle: "))
    theta_rad = np.radians(theta)

    point = np.array([[x],[y],[z],[1]])

    translate1 = np.array([[1,0,0,-fx],[0,1,0,-fy],[0,0,1,-fz],[0,0,0,1]])

    Rz = np.array([
        [np.cos(theta_rad), -np.sin(theta_rad), 0,0],
        [np.sin(theta_rad),  np.cos(theta_rad), 0,0],
        [0,0,1,0],
        [0,0,0,1]
    ])

    translate2 = np.array([
        [1,0,0,fx],
        [0,1,0,fy],
        [0,0,1,fz],
        [0,0,0,1]
    ])

    temp1 = np.dot(translate1, point)
    temp2 = np.dot(Rz, temp1)
    result = np.dot(translate2, temp2)

    xnew, ynew, znew = result[0][0], result[1][0], result[2][0]

    fig = plt.figure(figsize=(8,6))
    ax = fig.add_subplot(111, projection='3d')

    ax.scatter(x, y, z, color="red")
    ax.text(x, y, z, f"P({x},{y},{z})")

    ax.scatter(fx, fy, fz, color="green")
    ax.text(fx, fy, fz, f"F({fx},{fy},{fz})")

    ax.scatter(xnew, ynew, znew, color="blue")
    ax.text(xnew, ynew, znew,f"P'({xnew:.2f},{ynew:.2f},{znew:.2f})")

    ax.plot([fx, x], [fy, y], [fz, z])
    ax.plot([fx, xnew], [fy, ynew], [fz, znew])

    ax.set_title("3D Rotation about Fixed Point")
    plt.show()

choice = input("Enter dimension (2/3): ").strip()

if choice == "2":
    rotation_2d_fixed()
else:
    rotation_3d_fixed()