# Vector Operations in 3D — Study Guide
> Source file: `Vector operation.py`

---

## 1. What Is This?
- This script performs fundamental 3D vector math, including addition, subtraction, and angle calculation. It visualizes vectors as arrows (quivers) in a 3D coordinate system.
- **Real-world use case:** Calculating the movement of a camera (velocity), finding the direction of light hitting a surface, or determining the distance between two objects in a 3D world.
- **Visual Output:** A 4-panel window showing:
  1. The two original vectors.
  2. The result of Addition (Tip-to-tail).
  3. The result of Subtraction.
  4. The calculated angle between them.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Magnitude (Norm) | Angle calculation. | The "length" of a vector: $\sqrt{x^2 + y^2 + z^2}$. |
| Dot Product | Angle calculation. | $a \cdot b = |a| |b| \cos \theta$. |
| Vector Algebra | Addition/Subtraction. | Operations performed component-wise (e.g., $x_1 + x_2$). |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `ax.quiver()` | Visualization. | Draws a vector as an arrow from an origin to a direction. |
| `np.linalg.norm` | Math. | A helper to calculate the magnitude of a vector. |

---

## 3. Core Math & Theory

### Basic Operations:
Given vectors $\vec{a} = [a_x, a_y, a_z]$ and $\vec{b} = [b_x, b_y, b_z]$:
- **Addition:** $\vec{a} + \vec{b} = [a_x+b_x, a_y+b_y, a_z+b_z]$
- **Subtraction:** $\vec{a} - \vec{b} = [a_x-b_x, a_y-b_y, a_z-b_z]$

### Angle Calculation:
$\cos \theta = \frac{\vec{a} \cdot \vec{b}}{|\vec{a}| |\vec{b}|}$
$\theta = \arccos\left(\frac{a_x b_x + a_y b_y + a_z b_z}{\sqrt{a_x^2+a_y^2+a_z^2} \sqrt{b_x^2+b_y^2+b_z^2}}\right)$

---

## 4. Code Breakdown

### Block 1: Angle Calculation Logic
```python
angle = np.degrees(np.arccos(np.dot(a,b)/(np.linalg.norm(a)*(np.linalg.norm(b)))))
```
**What this block does:**
- Implements the dot product formula for the angle.
- Converts the result from radians to degrees for human readability.

### Block 2: Plotting Loop
```python
for label,vector,color in vectors:
    ax.quiver(0,0,0,vector[0],vector[1],vector[2],color=color)
    ax.text(vector[0],vector[1],vector[2],label,color=color,fontsize=12)
```
**What this block does:**
- Iterates through a list of vectors to draw.
- `ax.quiver(0,0,0, ...)` → Starts every vector at the origin $(0,0,0)$.
- Adds a text label at the tip of the arrow.

### Block 3: Subplot Layout
```python
for i, (title, vectors) in enumerate(plots):
    ax = fig.add_subplot(2, 2, i+1, projection="3d")
```
**What this block does:**
- Creates a $2 \times 2$ grid of plots automatically.
- Each plot gets its own title and set of vectors.

---

## 5. Visual Output Description
- **Colors:** Red (Vector a), Blue (Vector b), Green (Addition), Purple (Subtraction).
- **Arrows:** Distinct 3D arrows showing direction and magnitude.
- **Axes:** The code draws custom red, blue, and green lines to represent the X, Y, and Z axes for better orientation.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. What is the dot product of two perpendicular vectors?
   - **Hint:** 0 (because $\cos 90 = 0$).
2. What does vector subtraction $(\vec{a} - \vec{b})$ represent geometrically?
   - **Hint:** The vector pointing from the tip of $\vec{b}$ to the tip of $\vec{a}$.
3. How do you find a unit vector in the direction of $\vec{a}$?
   - **Hint:** $\vec{a} / |\vec{a}|$.

### Code Modification Questions
1. Modify the code to also calculate and plot the Cross Product $(\vec{a} \times \vec{b})$.
   - **Hint:** Use `np.cross(a, b)` and add it to the `plots` list.
2. Change the limit of the axes from 10 to 20.
   - **Hint:** Change `limit = 10` to `limit = 20`.

---

## 7. Common Mistakes & Pitfalls
1. **Division by Zero:** If one of the vectors is a zero vector $[0,0,0]$, the angle calculation will fail (NaN).
2. **Order of Operations:** Forgetting the parentheses around the denominator in the angle formula.
3. **Quiver Parameters:** Forgetting that `quiver` expects `(x, y, z, u, v, w)` where `u, v, w` is the direction vector.
4. **Radians vs Degrees:** Forgetting to wrap the `arccos` result in `np.degrees()`.

---

## 8. Quick Revision Summary
- Vectors have both **Magnitude** and **Direction**.
- Addition follows the **Parallelogram Law**.
- Angle is derived from the **Dot Product**.
- Subtraction is useful for finding **relative vectors**.
- Use `np.linalg.norm` for length and `np.dot` for products.
- `ax.quiver` is the standard way to visualize vectors in Matplotlib.
