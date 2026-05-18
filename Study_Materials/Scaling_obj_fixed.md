# Scaling Objects About a Fixed Point — Study Guide
> Source file: `Scaling_obj_fixed.py`

---

## 1. What Is This?
- This is the most advanced version of scaling. It applies a composite transformation to an entire 3D object so that it grows or shrinks relative to a specific "pivot" point $(fx, fy, fz)$.
- **Real-world use case:** Resizing a 3D character around its feet (so it doesn't sink into the floor) or scaling a solar system model relative to the sun's center.
- **Visual Output:** An original wireframe cube, a red dot representing the fixed point, and a second wireframe cube representing the scaled result.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Matrix Concatenation | To apply three steps in one go. | Multiplying $T_2 \cdot S \cdot T_1$ to create a single "transformation pipeline." |
| Invariant Point | To verify the result. | The property that the fixed point $(fx, fy, fz)$ remains unchanged after the transformation. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `ax.scatter()` | To visualize the pivot point. | Drawing a single point in 3D space to show the center of scaling. |
| `ax.text()` | To label the fixed point. | Adding coordinates as text next to the pivot for clarity. |

---

## 3. Core Math & Theory

### The Full 3D Sequence:
1. $T_1 = \begin{vmatrix} 1 & 0 & 0 & -fx \\ 0 & 1 & 0 & -fy \\ 0 & 0 & 1 & -fz \\ 0 & 0 & 0 & 1 \end{vmatrix}$ (Translate to Origin)
2. $S = \begin{vmatrix} sx & 0 & 0 & 0 \\ 0 & sy & 0 & 0 \\ 0 & 0 & sz & 0 \\ 0 & 0 & 0 & 1 \end{vmatrix}$ (Scale)
3. $T_2 = \begin{vmatrix} 1 & 0 & 0 & fx \\ 0 & 1 & 0 & fy \\ 0 & 0 & 1 & fz \\ 0 & 0 & 0 & 1 \end{vmatrix}$ (Translate back)

**Final Calculation:**
$Object_{new} = (T_2 \cdot S \cdot T_1 \cdot Object_{old}^T)^T$

---

## 4. Code Breakdown

### Block 1: The Composite Logic
```python
def scaling_obj_fixed(points,sx,sy,sz,fx,fy,fz):
    ones = np.ones((points.shape[0],1))
    homo_obj = np.hstack((points,ones))

    translate1 = np.array([[1,0,0,-fx], [0,1,0,-fy], [0,0,1,-fz], [0,0,0,1]])
    scale = np.array([[sx,0,0,0], [0,sy,0,0], [0,0,sz,0], [0,0,0,1]])
    translate2 = np.array([[1,0,0,fx], [0,1,0,fy], [0,0,1,fz], [0,0,0,1]])
    
    temp1 = np.dot(translate1,homo_obj.T)
    temp2 = np.dot(scale,temp1)
    result = np.dot(translate2,temp2).T

    return result[:, :3]
```
**What this block does:**
- It performs the translation to origin, scaling, and translation back for all vertices of the cube at once.
- Uses intermediate variables (`temp1`, `temp2`) to process the matrix chain.

**Line-by-line explanation:**
- `translate1` → Note the negative signs; we are subtracting the pivot coordinates from every vertex.
- `temp2 = np.dot(scale, temp1)` → Scaled values are now relative to the pivot.
- `result = np.dot(translate2, temp2).T` → Pivot is added back; vertices are now in their final "world" positions.

### Block 2: Visualization
```python
ax.scatter(fx,fy,fz,color="red")
ax.text(fx,fy,fz,f"f({fx},{fy},{fz})")
```
**What this block does:**
- Places a red marker at the fixed point coordinates.
- Adds a text label showing exactly where the "pivot" is.

---

## 5. Visual Output Description
- **Cube 1:** Original wireframe cube.
- **Red Dot:** The "anchor" of the transformation.
- **Cube 2:** The scaled cube. 
- **Key Observation:** If the Red Dot is *inside* the original cube, the scaled cube will grow/shrink around it. If the Red Dot is *outside*, the cube will appear to move towards or away from the dot while changing size.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Derive the composite matrix for scaling about $(1, 1, 1)$ with $S=2$.
   - **Hint:** Substitute $fx=1, fy=1, fz=1$ and $sx=2, sy=2, sz=2$ into the matrices and multiply.
2. What happens if $sx, sy, sz$ are all 1?
   - **Hint:** The object does not change at all (Identity transformation).
3. If the fixed point is one of the vertices of the cube, what happens to that vertex?
   - **Hint:** It stays exactly where it is.

### Code Modification Questions
1. Combine the three matrices into a single matrix `M` before applying to `homo_obj`.
   - **Hint:** `M = translate2 @ scale @ translate1`.
2. Add a loop to draw lines from the fixed point to each vertex of the scaled cube.
   - **Hint:** `ax.plot([fx, p[0]], [fy, p[1]], [fz, p[2]])` inside a loop.

---

## 7. Common Mistakes & Pitfalls
1. **Sign Error:** Mixing up $-fx$ and $+fx$ is the #1 cause of failure in exams.
2. **Transpose Error:** Not transposing the point matrix, leading to `(4,4) dot (8,3)` which is a math error.
3. **Scatter Plotting:** Forgetting to plot the fixed point, making it impossible to verify if the scaling "looks right."
4. **Input Types:** Entering a fixed point as `fx,fy,fz` but only providing two numbers.

---

## 8. Quick Revision Summary
- Scaling about a fixed point is a **Composite Transformation**.
- Steps: **Translate $(-F)$** $\rightarrow$ **Scale** $\rightarrow$ **Translate $(+F)$**.
- $P' = T(F) \cdot S \cdot T(-F) \cdot P$.
- The fixed point acts as the center of the universe for the duration of the scaling.
- Vectorized implementation in NumPy handles all vertices of an object in one go.
