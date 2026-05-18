# 3D Object Rotation About a Fixed Point — Study Guide
> Source file: `Rotate_object_fixed.py`

---

## 1. What Is This?
- This script performs a composite transformation to rotate a 3D wireframe cube around an arbitrary pivot point $(xf, yf, zf)$ instead of the origin.
- **Real-world use case:** Rotating a door around its hinges, a planet around a sun (if the sun isn't at the origin), or a mechanical arm around its joint.
- **Visual Output:** Two cubes (Original and Rotated) and a red marker showing the fixed point (the "hinge").

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Pivot Point | The center of rotation. | A point that stays fixed while everything else moves in a circle around it. |
| Matrix Composition | To combine 3 steps into 1. | $T_{back} \cdot R \cdot T_{to\_origin}$. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.hstack` | Homogeneous conversion. | Adding the 4th dimension (1) to vertices for 4x4 matrix multiplication. |
| `ax.plot` | Wireframe drawing. | Drawing lines between vertices to create the look of a solid cube. |

---

## 3. Core Math & Theory

### The "Translate-Rotate-Translate" Sequence:
1. **Translate the Pivot to Origin:** $T(-xf, -yf, -zf)$
2. **Rotate:** $R_z(\theta)$ (Rotation about Z-axis)
3. **Translate back:** $T(xf, yf, zf)$

**The Rotation Matrix ($R_z$):**
| cos θ  -sin θ  0  0 |
| sin θ   cos θ  0  0 |
|  0       0     1  0 |
|  0       0     0  1 |

**Why the 3 steps?** Rotation formulas only work for points rotating around $(0,0,0)$. By moving our desired pivot point to the origin first, we can use the simple formulas, then move everything back to its rightful place.

---

## 4. Code Breakdown

### Block 1: The Transformation Function
```python
def rotation_fixed_point(points, theta, xf, yf, zf):
    ...
    T1 = np.array([[1,0,0,-xf], [0,1,0,-yf], [0,0,1,-zf], [0,0,0,1]])
    Rz = np.array([[np.cos(theta_rad), -np.sin(theta_rad),0,0],
                   [np.sin(theta_rad),  np.cos(theta_rad),0,0],
                   [0,0,1,0], [0,0,0,1]])
    T2 = np.array([[1,0,0,xf], [0,1,0,yf], [0,0,1,zf], [0,0,0,1]])

    temp1 = np.dot(T1, homo_object.T)
    temp2 = np.dot(Rz, temp1)
    result = np.dot(T2, temp2).T
    ...
```
**What this block does:**
- Prepares the three matrices: $T_1$ (to origin), $R_z$ (spin), $T_2$ (back).
- Multiplies them in the correct sequence.
- Applies the logic to every vertex of the `cube` simultaneously.

**Line-by-line explanation:**
- `T1` uses negative coordinates to "center" the pivot.
- `temp2 = np.dot(Rz, temp1)` performs the actual rotation.
- `.T` is used at the end to turn the columns back into rows for easy plotting.

---

## 5. Visual Output Description
- **Perspective:** A 3D view where you can see the cube "swinging" around the red dot.
- **Fixed Point:** Represented by a red scatter point $F(xf, yf, zf)$.
- **Edges:** Lines connecting vertices. The rotated cube will look identical in shape to the original but will be oriented differently.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. What happens if you rotate $360^\circ$?
   - **Hint:** The rotated cube will perfectly overlap the original cube (Identity transformation).
2. Is the order $T_2 \cdot R \cdot T_1$ the same as $T_1 \cdot R \cdot T_2$?
   - **Hint:** Absolutely not! Matrix multiplication is non-commutative. The order is vital.
3. If the pivot point is inside the cube, how does the movement differ from when the pivot is outside?
   - **Hint:** Inside: the cube spins "on its own axis". Outside: the cube "orbits" the pivot.

### Code Modification Questions
1. Modify the code to rotate about the Y-axis.
   - **Hint:** Redefine the `Rz` matrix to follow the Y-axis rotation pattern (keeping Y constant).
2. Change the code to rotate by a negative angle.
   - **Hint:** The user can simply input a negative number, or you can multiply `theta` by -1.

---

## 7. Common Mistakes & Pitfalls
1. **Wrong Sign for Sine:** A very common error is putting the negative sign on `sin` in the wrong place.
2. **Missing Homogeneous '1':** If you don't add the 1 to vertices, the $4 \times 4$ matrices will fail to multiply.
3. **Sequential vs Concatenated:** Some students try to apply $T_1$, then $R$, then $T_2$ to the points one by one in a loop, which is much slower than matrix-matrix multiplication.
4. **Radians Error:** Forgetting to use `np.radians()` on the input `theta`.

---

## 8. Quick Revision Summary
- To rotate an object about point $F$: **Shift to origin** $\rightarrow$ **Rotate** $\rightarrow$ **Shift back**.
- Use 4x4 matrices for 3D transformations.
- `np.dot` is used for the matrix multiplication.
- Transpose (`.T`) handles the conversion between vertex lists and coordinate vectors.
- The fixed point remains unchanged: $F' = F$.
