# Oblique Projection (Points) — Study Guide
> Source file: `Oblique_point.py`

---

## 1. What Is This?
- Oblique projection is a type of parallel projection where the projectors are not perpendicular to the projection plane. In this technique, the 3D depth (Z-axis) is "leaned" onto the 2D plane at a specific angle and factor.
- **Real-world use case:** Architectural drawings, engineering blueprints, and "retro" 2.5D video games (like early SimCity or Ultima) where the depth is visible but not perspectively correct.
- **Visual Output:** An original 2D point (representing the front face) and its projected 3D counterpart are shown on a flat 2D grid.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Parallel Projection | Theoretical Category. | A projection where the lines of sight (projectors) are parallel to each other. |
| Receding Axis | To represent depth. | The Z-axis is drawn at an angle to show depth on a 2D surface. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `plt.axis("equal")` | Geometric accuracy. | Ensures that a circle looks like a circle and the projection angle is visually correct. |

---

## 3. Core Math & Theory

### The Oblique Projection Formula:
- $x_{proj} = x + z \cdot l \cos \theta$
- $y_{proj} = y + z \cdot l \sin \theta$

**Where:**
- $l$: The projection factor (ratio of the projected length of the Z-axis).
- $\theta$: The angle at which the receding (Z) axis is drawn.

**Common Types:**
1. **Cavalier Projection:** $l = 1$ (Full depth is preserved).
2. **Cabinet Projection:** $l = 0.5$ (Depth is halved to look more "natural").

**Transformation Matrix:**
| 1  0  l·cos θ  0 |
| 0  1  l·sin θ  0 |
| 0  0      0     0 |
| 0  0      0     1 |

---

## 4. Code Breakdown

### Block 1: Input and Parameters
```python
x, y, z = map(int, input("Enter point (x y z): ").split())
theta = float(input("Enter projection angle: "))
l = float(input("Enter projection factor l: "))
theta_rad = np.radians(theta)
```
**What this block does:**
- Gets the 3D coordinates and projection style (angle and factor) from the student.

### Block 2: Matrix Application
```python
projection = np.array([
    [1, 0, l*np.cos(theta_rad), 0],
    [0, 1, l*np.sin(theta_rad), 0],
    [0, 0, 0,                   0],
    [0, 0, 0,                   1]
])

result = np.dot(projection, point)
xnew,ynew = result[0][0],result[1][0]
```
**What this block does:**
- Constructs the projection matrix.
- Notice the 3rd row is all zeros; this "flattens" the Z-dimension, which is the goal of any projection.
- The Z-information is however "baked" into the X and Y results via the `l*cos` and `l*sin` terms in the first two rows.

---

## 5. Visual Output Description
- **Dots:** One Red dot at $(x,y)$ and one Blue dot at the projected coordinate.
- **Connection:** A line segment between them.
- **Observation:** If $z=0$, the dots overlap. The larger the $z$ and $l$, the further the blue dot moves from the red dot.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. What is the difference between Cavalier and Cabinet projections?
   - **Hint:** In Cavalier $l=1$; in Cabinet $l=0.5$.
2. Why is the third row of the matrix $[0, 0, 0, 0]$?
   - **Hint:** Because a 2D projection plane does not have a Z-axis; the depth information is converted into X/Y shifts.
3. Is Oblique projection a perspective projection?
   - **Hint:** No, it is a parallel projection because the Z-axis doesn't converge to a vanishing point.

### Code Modification Questions
1. Modify the code to automatically use Cabinet projection ($l=0.5, \theta=63.4^\circ$).
   - **Hint:** Hardcode `l = 0.5` and `theta = 63.4`.
2. Change the marker style of the projected point to an 'X'.
   - **Hint:** Use `plt.scatter(..., marker='x')`.

---

## 7. Common Mistakes & Pitfalls
1. **Misinterpreting $l$:** Students often think $l$ is a scaling factor for the whole object, but it only affects the "receding" (Z) depth.
2. **Angle in Degrees:** Failing to convert $\theta$ to radians before using `np.cos`.
3. **Axis Scaling:** If `plt.axis("equal")` is missing, a $45^\circ$ projection might look like $30^\circ$ because the X and Y axes have different pixel scales.

---

## 8. Quick Revision Summary
- Oblique projection: 3D to 2D parallel projection.
- Formula: $x' = x + zL\cos\theta, y' = y + zL\sin\theta$.
- Z-axis is effectively "flattened" onto the XY plane.
- **Cabinet** ($l=0.5$) looks more realistic than **Cavalier** ($l=1$).
- Preserves the face parallel to the projection plane without distortion.
