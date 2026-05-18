import numpy as np
import matplotlib.pyplot as plt

p1 = np.array([0,0])
n1 = np.array([1,1])

p2 = np.array([0,4])
n2 = np.array([1,-1])

A = np.array([
    [n1[0],n1[1]],
    [n2[0],n2[1]]
])

C = np.array([np.dot(n1,p1),np.dot(n2,p2)])
try:
    intersection = np.linalog.solve(A,C)
except:
    intersection = None

print("Intersection: ",intersection)

plt.figure()
t = np.linspace(-5,5,100)
x1 = p1 + np.array([-n1[1],n1[0]])*t
x2 = p2 + np.array([-n2[1], n2[0]])*t

plt.plot(x1[:,0],x1[:,1],"red")
plt.plot(x2[:,0],x2[:,1],"blue")

if intersection is not None:
    plt.scatter(intersection[0],intersection[1],color="green")

plt.axhline(0,colore="gray")
plt.axvline(0,color="gray")
plt.grid(True)
plt.title("Point-normal line intersection")
plt.show()

