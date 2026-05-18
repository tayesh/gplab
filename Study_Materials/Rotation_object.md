# Rotation of 3D Objects — Study Guide
> Source file: `Rotation_object.py`

---

## 1. What Is This?
- This script demonstrates how to rotate an entire 3D object (a cube) around the Z-axis, centered at the origin $(0,0,0)$.
- **Real-world use case:** A spinning coin on a table, a radar dish rotating, or a character turning in place at the center of the world.
- **Visual Output:** The original cube and the rotated cube are displayed together, showing the orientation change in 3D space.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Axis of Rotation | To define the "pole" of movement. | The imaginary line that the object spins around (Z-axis in this case). |
| Matrix Dimension | To match 3D vertices. | Using 4x4 matrices to handle 3D data. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.hstack` | Matrix math. | Combining the $N \times 3$ vertex matrix with a column of 1s. |
| `ax.view_init` | Viewing. | (Optional) used to change the angle from which the 3D plot is viewed. |

---

## 3. Core Math & Theory

### 3D Rotation Matrix about Z-axis:
| cos θ  -sin θ  0  0 |
| sin θ   cos θ  0  0 |
|  0       0     1  0 |
|  0       0     0  1 |

**Why the Z-axis?**
In this matrix, notice the 3rd row and 3rd column:
- $z' = 0 \cdot x + 0 \cdot y + 1 \cdot z + 0 \cdot 1 = z$
This proves that the Z-coordinate never changes, making it a "Rotation about Z".

**Applying to an Object:**
Instead of one point, we have a matrix $P$ of vertices.
$P_{new} = (R_z \cdot P_{homo}^T)^T$

---

## 4. Code Breakdown

### Block 1: The Object Matrix
```python
cube = np.array([
    [0,0,0],[1,0,0],
    [1,1,0],[0,1,0],
    [0,0,1],[1,0,1],
    [1,1,1],[0,1,1]
])
```
**What this block does:**
- Defines a unit cube.
- The base of the cube lies on the $Z=0$ plane, and the top lies on the $Z=1$ plane.

### Block 2: Vectorized Rotation
```python
def rotation_object(points,theta):
    theta_rad = np.radians(theta)
    ones = np.ones((points.shape[0],1))
    homo_object = np.hstack((points,ones))

    Rz = np.array([[np.cos(theta_rad),-np.sin(theta_rad),0,0],
                   [np.sin(theta_rad),np.cos(theta_rad),0,0],
                   [0,0,1,0],
                   [0,0,0,1]])
    result = np.dot(Rz,homo_object.T).T
    return result[:,:3]
```
**What this block does:**
- Standard process: Radians $\rightarrow$ Homogeneous $\rightarrow$ Matrix Dot $\rightarrow$ Result.
- Efficiently calculates all 8 new vertex positions in one line.

---

## 5. Visual Output Description
- **Shapes:** Two wireframe cubes.
- **Movement:** The original cube has edges parallel to the X and Y axes. The rotated cube's edges will be at an angle to the axes.
- **Center:** If the cube starts at $(0,0,0)$, it will appear to rotate "around its corner" rather than its center.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. How would you rotate about the Y-axis instead?
   - **Hint:** The matrix would be: $[[\cos, 0, \sin, 0], [0, 1, 0, 0], [-\sin, 0, \cos, 0], [0, 0, 0, 1]]$.
2. What is the determinant of a rotation matrix?
   - **Hint:** Always 1. Rotation does not change the volume/area of the object.
3. Does the order of rotation and scaling matter?
   - **Hint:** Yes. Rotating then scaling is different from scaling then rotating (unless the scale is uniform).

### Code Modification Questions
1. Modify the code to center the cube at the origin before rotating.
   - **Hint:** Subtract 0.5 from all X, Y, and Z coordinates in the initial `cube` array.
2. Draw the original cube as a grey dashed line.
   - **Hint:** `ax.plot(..., color='grey', linestyle='--')`.

---

## 7. Common Mistakes & Pitfalls
1. **Thinking 2D = 3D:** Using a 3x3 matrix on 3D vertices will crash the program.
2. **Wait for input:** Students often forget that `input()` blocks the code; they think the program crashed when it's actually waiting for them to type an angle.
3. **Axis Confusion:** Being surprised when the "top" of the cube spins but the "bottom" stays at the origin.
4. **Missing imports:** Using `np` without `import numpy as np`.

---

## 8. Quick Revision Summary
- 3D Rotation requires an **axis of rotation**.
- This script uses the **Z-axis** ($z' = z$).
- Use **homogeneous coordinates** (add a column of 1s).
- The matrix dot product $R \cdot P$ handles all vertices at once.
- Wireframes are rendered by connecting the new vertex coordinates using the `edges` indices.
- Rotation angle must be in **radians**.
