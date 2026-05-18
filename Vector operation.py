import numpy as np
import matplotlib.pyplot as plt

a = np.array([3,-2,6])
b = np.array([5,6,-7])

angle = np.degrees(np.arccos(np.dot(a,b)/(np.linalg.norm(a)*(np.linalg.norm(b)))))

plots = [("Original vector", [("a", a, "red"), ("b", b, "blue")]),
         ("Addition", [("a", a, "red"), ("b", b, "blue"), ("a+b", a+b, "green")]),
         ("Subtraction", [("a", a, "red"), ("b", b, "blue"), ("a-b", a-b, "purple")]),
         (f"Angle:{angle:.2f}", [("a", a, "red"), ("b", b, "blue")])]

fig = plt.figure(figsize=(10, 8))

for i, (title, vectors) in enumerate(plots):
    ax = fig.add_subplot(2, 2, i+1, projection="3d")

    limit = 10

    ax.set_xlim(-limit,limit)
    ax.set_ylim(-limit,limit)
    ax.set_zlim(-limit,limit)

    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    ax.set_zlabel("Z-axis")

    ax.plot([-limit,limit],[0,0],[0,0],color="red")
    ax.plot([0,0],[-limit,limit],[0,0],color="blue")
    ax.plot([0,0],[0,0],[-limit,limit],color="green")

    for label,vector,color in vectors:
        ax.quiver(0,0,0,vector[0],vector[1],vector[2],color=color)
        ax.text(vector[0],vector[1],vector[2],label,color=color,fontsize=12)
        ax.set_title(title)
plt.tight_layout()
plt.show()


