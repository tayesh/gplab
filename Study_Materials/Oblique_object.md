# Oblique Projection (Objects) — Study Guide
> Source file: `Oblique_object.py`

---

## 1. What Is This?
- This script applies oblique projection to a 3D wireframe cube. It shows how the entire object "leans" to reveal its depth while keeping its front face as a perfect square.
- **Real-world use case:** Visualizing 3D objects on paper or 2D screens without the complexity of vanishing points. Very common in technical illustrations.
- **Visual Output:** A split window. On the left: the original 3D cube. On the right: the 2D oblique projection of that cube.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Parallel Projectors | Core concept. | Unlike human eyes, the lines of projection never meet at a point. |
| Invariant Face | To understand the view. | The face at $Z=0$ remains a square, while the faces with $Z > 0$ are shifted. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `fig.add_subplot(121)` | Comparison. | Creates a layout with two plots side-by-side (1 row, 2 columns, index 1). |
| `plt.tight_layout()` | Aesthetics. | Prevents the titles and axes of the two plots from overlapping. |

---

## 3. Core Math & Theory

### The Projection Logic:
The code uses a $4 \times 4$ matrix but only extracts the first two columns for the final result.

**Matrix:**
| 1  0  l·cos θ  0 |
| 0  1  l·sin θ  0 |
| 0  0      0     0 |
| 0  0      0     1 |

**Step-by-step for the Object:**
1. Every vertex $(x, y, z)$ is converted to $(x_{proj}, y_{proj})$.
2. The lines (edges) are redrawn using these new 2D coordinates.
3. The result is a 2D shape that "looks" 3D.

---

## 4. Code Breakdown

### Block 1: Subplot Setup
```python
fig = plt.figure(figsize=(10,6))
ax1 = fig.add_subplot(121, projection="3d")
...
ax2 = fig.add_subplot(122)
```
**What this block does:**
- Prepares a dual-view window.
- `ax1` is for the 3D world view (using `projection="3d"`).
- `ax2` is for the 2D projected view (standard 2D plot).

### Block 2: The Object Projection Function
```python
def oblique_projection(points, theta, l):
    ...
    result = np.dot(projection, homo_obj.T).T
    return result[:, :2]
```
**What this block does:**
- Applies the projection matrix to all 8 vertices of the cube.
- `return result[:, :2]` → Crucial step: It throws away the Z and W dimensions, returning only $(x, y)$ for 2D plotting.

### Block 3: Plotting the Projected Edges
```python
for edge in edges:
    p1, p2 = projected_cube[edge[0]], projected_cube[edge[1]]
    ax2.plot([p1[0],p2[0]], [p1[1],p2[1]])
```
**What this block does:**
- Uses the same `edges` connectivity list as the 3D cube.
- Plots lines on the 2D `ax2` axis using the projected $(x, y)$ coordinates.

---

## 5. Visual Output Description
- **Left Side:** A cube you can rotate in 3D.
- **Right Side:** A static 2D drawing. 
- **Effect:** You will see a square (the front face) and another square (the back face) shifted by an offset. Lines connect the corners of these two squares.
- **Control:** By changing $l$ and $\theta$, the back face moves around the front face.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Why does the front face of the cube look exactly like a square in the projection?
   - **Hint:** Because its $Z=0$, so the term $z \cdot l \cos \theta$ becomes 0, meaning $x' = x$ and $y' = y$.
2. What happens if the projection angle $\theta$ is $90^\circ$?
   - **Hint:** The depth shifts purely in the Y direction (upwards).
3. If $l=0$, what does the projection look like?
   - **Hint:** It looks like a simple 2D square (Orthographic projection from the front).

### Code Modification Questions
1. Modify the code to draw the projected edges in 'green'.
   - **Hint:** Add `color='green'` to the `ax2.plot()` call.
2. Label the vertices of the projected cube with their index numbers.
   - **Hint:** Use `ax2.text(p1[0], p1[1], str(i))` inside a loop.

---

## 7. Common Mistakes & Pitfalls
1. **Dimension Mismatch:** Trying to plot 3 columns in the 2D plot `ax2`.
2. **Missing Subplot:** Forgetting `add_subplot` and trying to plot both views on the same axes.
3. **Transpose Errors:** Not transposing `homo_obj` before the dot product.
4. **Input Logic:** Entering the angle in degrees but forgetting the internal conversion to radians.

---

## 8. Quick Revision Summary
- Oblique projection transforms a 3D object into a 2D drawing.
- It is a **Non-Perspective Parallel Projection**.
- Front faces (at $Z=0$) are not distorted.
- Depth is represented by shifting coordinates based on $Z$.
- Common angles: $30^\circ, 45^\circ$.
- $l=0.5$ is Cabinet; $l=1.0$ is Cavalier.
