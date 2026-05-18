# Camera (Perspective) Projection of Objects — Study Guide
> Source file: `Camera_object.py`

---

## 1. What Is This?
- This script applies perspective projection to a full 3D cube. It demonstrates the "foreshortening" effect where the back face of the cube appears smaller than the front face, even though they are the same size in 3D space.
- **Real-world use case:** Rendering any 3D object in a modern game engine.
- **Visual Output:** A side-by-side view. Left: The cube in 3D world space. Right: The "Photo" of the cube as seen by the camera, projected onto a 2D pixel grid.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| View Matrix | Camera positioning. | Combining translation and rotation to define the camera's vantage point. |
| Z-Buffer (Implicit) | Depth ordering. | (Note: This code doesn't implement Z-buffering, so all edges are drawn regardless of depth). |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `projected.append()` | Collection. | Iteratively calculating and storing the projected 2D coordinates for every vertex. |
| `ax2.scatter(cx, cy)` | Reference. | Marking the center of the image (optical center). |

---

## 3. Core Math & Theory

### The Projection Loop:
For every vertex $V$ in the cube:
1. $V_{camera} = R \cdot (V_{world} - C_{camera})$
2. $V_{norm} = [x, y] = [V_{camera,x}/V_{camera,z}, V_{camera,y}/V_{camera,z}]$
3. $V_{pixel} = [u, v] = [f_x \cdot x + c_x, f_y \cdot y + c_y]$

**Why it looks real:**
Because we divide by $Z$ for every single vertex, the lines connecting them naturally "taper" towards a vanishing point. This is the fundamental difference between Parallel (Oblique) and Perspective (Camera) projection.

---

## 4. Code Breakdown

### Block 1: The `project_point` Function
```python
def project_point(p):
    pc = np.dot(Rz, (p - C)) # World -> Camera
    X, Y, Z = pc
    x = X / Z                # Perspective Division
    y = Y / Z
    u = fx * x + cx          # Scaling to Pixels
    v = fy * y + cy
    return u, v
```
**What this block does:**
- Encapsulates the entire projection pipeline into a single reusable function.
- Takes a 3D coordinate and returns its 2D screen coordinate.

### Block 2: Batch Processing
```python
projected = []
for p in cube:
    projected.append(project_point(p))
projected = np.array(projected)
```
**What this block does:**
- Runs the projection for all 8 vertices of the cube.
- Converts the list into a NumPy array for easy indexing during plotting.

### Block 3: Plotting
```python
for e in edges:
    p1, p2 = projected[e[0]], projected[e[1]]
    ax2.plot([p1[0],p2[0]], [p1[1],p2[1]])
```
**What this block does:**
- Connects the projected dots on the 2D plane to form the cube's edges.

---

## 5. Visual Output Description
- **Vanishing Points:** You will notice that the parallel lines of the cube appear to converge.
- **Orientation:** Because the camera is at $(1, 1, 2)$ and looking slightly rotated, the cube will appear at an angle.
- **Principal Point:** A red dot marks the center of the image.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Why does the back face of the cube look smaller?
   - **Hint:** Its vertices have a larger $Z$ value in camera space, so when we divide $X$ and $Y$ by $Z$, the resulting screen coordinates are closer to the center.
2. What happens if the camera moves closer to the cube?
   - **Hint:** $Z$ decreases, so $X/Z$ and $Y/Z$ increase, making the cube appear larger (filling the screen).
3. If $f_x$ and $f_y$ are doubled, what is the visual effect?
   - **Hint:** The object appears twice as large (Digital Zoom).

### Code Modification Questions
1. Change the camera position to be directly above the cube.
   - **Hint:** Set `C = np.array([0.5, 0.5, 5])` and rotate the camera to look down.
2. Draw the vertices as small blue circles on the 2D plot.
   - **Hint:** `ax2.scatter(projected[:, 0], projected[:, 1], color='blue')`.

---

## 7. Common Mistakes & Pitfalls
1. **Division by Zero:** If $Z$ is 0, the code will crash. Real engines use "Near Plane Clipping" to prevent this.
2. **Inverted Y-axis:** In many image libraries, $Y=0$ is at the top. Matplotlib's $Y=0$ is at the bottom.
3. **World vs Local:** Confusing the cube's world coordinates $(0..1)$ with the camera's view.
4. **Non-vectorized loop:** While the code uses a loop, for thousands of points, one should use a matrix operation like in the Oblique projection examples.

---

## 8. Quick Revision Summary
- Camera Projection = **Realistic View**.
- Dividing by $Z$ is the core step.
- Intrinsic Matrix ($K$) converts normalized units to pixels.
- $f$ = Zoom; $(cx, cy)$ = Image Center.
- Perspective projection does **not** preserve parallel lines (they converge).
- $P_{pixel} = K \cdot [X/Z, Y/Z, 1]^T$.
