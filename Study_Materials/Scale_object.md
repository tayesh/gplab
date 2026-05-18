# 3D Object Scaling — Study Guide
> Source file: `Scale_object.py`

---

## 1. What Is This?
- This script scales a full 3D object (a cube) relative to the origin. It demonstrates how to transform a collection of vertices simultaneously using NumPy's vectorized operations.
- **Real-world use case:** Resizing a 3D model in a scene, creating a "mini-map" version of a larger environment, or implementing a "giant mode" power-up for a game character.
- **Visual Output:** Two wireframe cubes in 3D. The original cube (usually at $(0,0,0)$ to $(1,1,1)$) and a larger or smaller version depending on the input factors.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Vertices ($P$) | To define the cube's structure. | A matrix where each row is a point in 3D space. |
| Edge Connectivity | To draw the wireframe. | A list of pairs that tell the computer which dots to connect with lines. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.ones` | To create homogeneous coordinates. | Generates a column of 1s to match the 4x4 transformation matrix. |
| `ax.set_zlabel` | For 3D orientation. | Labels the vertical axis so the user understands the depth. |

---

## 3. Core Math & Theory

### The Object Matrix Transformation:
1. **Vertices:** $P = \begin{vmatrix} x_1 & y_1 & z_1 \\ \vdots & \vdots & \vdots \\ x_n & y_n & z_n \end{vmatrix}$
2. **Homogeneous Expansion:** Add a column of 1s to $P \rightarrow P_{homo}$ ($N \times 4$).
3. **Scaling Matrix ($S$):**
| sx  0   0   0 |
| 0   sy  0   0 |
| 0   0   sz  0 |
| 0   0   0   1 |

4. **Batch Multiplication:** $P'_{homo} = (S \cdot P_{homo}^T)^T$.

**Visual Impact of Scaling factors:**
- If $sx=2, sy=1, sz=1$: The cube becomes a rectangular prism stretched along the X-axis.
- If $sx=0.5, sy=0.5, sz=0.5$: The cube shrinks uniformly by half.

---

## 4. Code Breakdown

### Block 1: The `scale_object` Function
```python
def scale_object(points, sx, sy, sz):
    ones = np.ones((points.shape[0], 1))
    homo_obj = np.hstack((points, ones))

    scale = np.array([[sx, 0,  0,  0],
                      [0, sy,  0,  0],
                      [0,  0, sz,  0],
                      [0,  0,  0,  1]])

    result = np.dot(scale, homo_obj.T).T
    return result[:, :3]
```
**What this block does:**
- Converts the list of vertices into homogeneous form.
- Multiplies the entire object by the scaling matrix in one `np.dot` call.
- Returns only the transformed X, Y, Z coordinates.

**Line-by-line explanation:**
- `homo_obj = np.hstack((points, ones))` → Combines the points with the required 4th dimension.
- `result = np.dot(scale, homo_obj.T).T` → Standard matrix-object multiplication pattern.
- `return result[:, :3]` → Discards the 'w' (homogeneous) component.

### Block 2: Iterative Plotting
```python
for edge in edges:
    p1 = cube[edge[0]]
    p2 = cube[edge[1]]
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], [p1[2], p2[2]])

for edge in edges:
    p1 = scaled_cube[edge[0]]
    p2 = scaled_cube[edge[1]]
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], [p1[2], p2[2]])
```
**What this block does:**
- Loops through the `edges` list twice.
- First loop draws the original object.
- Second loop draws the scaled object.

---

## 5. Visual Output Description
- **Perspective:** A 3D box showing two cubes.
- **Effect:** Since scaling is relative to the origin, the cube's "bottom-left-front" corner (if at $0,0,0$) will stay put, while the "top-right-back" corner will move.
- **Labels:** X-axis, Y-axis, and Z-axis are displayed to show the scale of units.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Is scaling an object commutative with translation?
   - **Hint:** No. $T \cdot S \neq S \cdot T$ in general. Order matters!
2. What is the difference between `scale_object` and scaling points in a loop?
   - **Hint:** Vectorized multiplication (`np.dot`) is much faster and more efficient for large models.
3. How many rows and columns are in the `homo_obj.T` matrix for a cube?
   - **Hint:** 4 rows and 8 columns.

### Code Modification Questions
1. Modify the code to plot the original cube in 'red' and the scaled one in 'blue'.
   - **Hint:** Add `color='red'` and `color='blue'` to the respective `ax.plot` calls.
2. Add a line of code to make the axes equal in scale.
   - **Hint:** `ax.set_aspect('equal')`.

---

## 7. Common Mistakes & Pitfalls
1. **Transpose Confusion:** Forgetting to transpose the object matrix before multiplication.
2. **Missing the '1':** If the scale matrix is 4x4, the object must have 4 components per vertex.
3. **Axis Overflow:** Scaling by a large factor (e.g., 100) might make the object disappear from the default viewport.
4. **Non-uniform distortion:** Scaling X by 2 and Y by 5 makes a square look like a rectangle; students often expect it to stay square.

---

## 8. Quick Revision Summary
- Object scaling = Apply scaling matrix to all vertices.
- $P'_{obj} = (S \cdot P_{obj}^T)^T$.
- Matrix diagonal is $[sx, sy, sz, 1]$.
- Wireframes are drawn by connecting indices defined in an `edges` list.
- Scaling relative to the origin moves the object in space unless the object is centered at $(0,0,0)$.
