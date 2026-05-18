import numpy as np
import matplotlib.pyplot as plt

def oblique_point():
    x, y, z = map(int, input("Enter point (x y z): ").split())

    # Projection parameters
    theta = float(input("Enter projection angle: "))
    l = float(input("Enter projection factor l: "))
    theta_rad = np.radians(theta)

    point = np.array([[x],[y],[z],[1]])

    # Oblique projection matrix
    projection = np.array([
        [1, 0, l*np.cos(theta_rad), 0],
        [0, 1, l*np.sin(theta_rad), 0],
        [0, 0, 0,                   0],
        [0, 0, 0,                   1]
    ])

    result = np.dot(projection, point)
    xnew,ynew = result[0][0],result[1][0]

    plt.figure(figsize=(8,6))

    plt.scatter(x, y, color="red")
    plt.text(x, y, f"Original ({x},{y})")

    plt.scatter(xnew, ynew, color="blue")
    plt.text(xnew, ynew,f"Projected ({xnew:.2f},{ynew:.2f})")

    plt.plot([x, xnew],[y, ynew])

    plt.title("Oblique Projection of 3D Point")
    plt.grid()
    plt.axis("equal")

    plt.show()

oblique_point()