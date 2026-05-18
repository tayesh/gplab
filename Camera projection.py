import numpy as np
import matplotlib.pyplot as plt

# World coordinate
Pw = np.array([[2], [1], [5]])
# Camera position
C = np.array([[1], [1], [1]])

# Rotation matrix
theta_rad = np.radians(30)
Rz = np.array([[np.cos(theta_rad), -np.sin(theta_rad), 0],
               [np.sin(theta_rad), np.cos(theta_rad), 0],
               [0, 0, 1]])

# Camera coordinate
Pc = np.dot(Rz, (Pw-C))

# Perspective projection
X, Y, Z = Pc[0][0], Pc[1][0], Pc[2][0]
x = X/Z
y = Y/Z

fx, fy = 800, 800
cx, cy = 320, 240

# Intrinsic matrix
K = np.array([[fx, 0, cx], [0, fy, cy], [0, 0, 1]])
u = fx*x+cx
v = fy*y+cy

# Final pixel coordinate
print(f"u:{u:.2f}")
print(f"v:{v:.2f}")

plt.figure(figsize=(10,6))
plt.scatter(u,v,color="red")
plt.text(u,v,f"P({u:.2f},{v:.2f})")

plt.scatter(cx,cy,color="blue")
plt.text(cx,cy,f"C({cx:.2f},{cy:.2f})")

plt.plot([cx,u],[cy,v])
plt.grid()
plt.show()





