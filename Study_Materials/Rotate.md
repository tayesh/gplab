# 2D and 3D Rotation — Study Guide
> Source file: `Rotate.py`

---

## 1. What Is This?
- Rotation is a transformation that turns a point or object around a fixed center (the origin in this script) by a specific angle $\theta$.
- **Real-world use case:** Rotating a game character to face a different direction, spinning a 3D model in a viewer, or calculating the hands' movement on a clock.
- **Visual Output:** An original point (red) and its rotated counterpart (blue) are shown. A line connects them, representing the arc segment of rotation.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Trigonometry | To calculate new X and Y positions. | Using Sine and Cosine functions to find coordinates on a circular path. |
| Radians vs Degrees | Python's math functions use Radians. | Most humans think in degrees (0-360), but computers require radians ($rad = deg \cdot \pi / 180$). |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.radians()` | To convert user input. | A NumPy helper that converts an angle from degrees to radians. |
| `np.cos()` / `np.sin()` | Matrix construction. | Functions that calculate the trigonometric values needed for the rotation matrix. |

---

## 3. Core Math & Theory

### 2D Rotation Formula (Counter-Clockwise):
- $x' = x \cos \theta - y \sin \theta$
- $y' = x \sin \theta + y \cos \theta$

**Transformation Matrix (2D):**
| cos θ  -sin θ  0 |
| sin θ   cos θ  0 |
|  0       0     1 |

### 3D Rotation (About Z-Axis):
In 3D, rotation happens around an axis. Rotating about the Z-axis means Z-coordinates stay the same, while X and Y change just like in 2D.

**Transformation Matrix (3D Z-Axis):**
| cos θ  -sin θ  0  0 |
| sin θ   cos θ  0  0 |
|  0       0     1  0 |
|  0       0     0  1 |

**Note on Direction:** Positive $\theta$ usually means counter-clockwise rotation in a right-handed coordinate system.

---

## 4. Code Breakdown

### Block 1: Angle Preparation
```python
theta = float(input("Enter rotation angle in degree: "))
theta_rad = np.radians(theta)
```
**What this block does:**
- Captures the rotation angle from the user.
- Immediately converts it to radians because `np.cos` and `np.sin` do not accept degrees.

### Block 2: 2D Rotation Implementation
```python
rotation = np.array([[np.cos(theta_rad),-np.sin(theta_rad),0],
                     [np.sin(theta_rad),np.cos(theta_rad),0],
                     [0,0,1]])

result = np.dot(rotation,point)
```
**What this block does:**
- Builds the 3x3 rotation matrix using trig functions.
- Applies the matrix to the point vector $[x, y, 1]^T$.

**Line-by-line explanation:**
- `np.cos(theta_rad)` → Calculates the horizontal component of rotation.
- `-np.sin(theta_rad)` → The negative sine in the first row is responsible for the "leftward" shift of the X-coordinate during rotation.

---

## 5. Visual Output Description
- **Points:** Red (Start) and Blue (End).
- **Trajectory:** You will notice that the Blue point is at the same distance from the origin $(0,0)$ as the Red point. This is because rotation preserves the distance to the center (radius).
- **Grid:** Matplotlib's grid helps verify that the rotation looks "circular."

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Why does the Z-coordinate remain unchanged in a 3D rotation about the Z-axis?
   - **Hint:** The Z-axis is the "pivot"; every point on that axis stays stationary, and every other point moves in a plane parallel to the XY-plane.
2. What is the rotation matrix for an angle of $90^\circ$ ($ \pi/2 $ radians)?
   - **Hint:** $\cos 90 = 0$, $\sin 90 = 1$. The matrix becomes $[[0, -1, 0], [1, 0, 0], [0, 0, 1]]$.
3. What is the inverse of a rotation matrix?
   - **Hint:** A rotation by $-\theta$, or simply the transpose of the matrix.

### Code Modification Questions
1. Modify the code to rotate about the X-axis instead of the Z-axis.
   - **Hint:** The matrix would keep X the same and change Y and Z (using $\cos/\sin$ in those rows).
2. Format the output text to show only 2 decimal places.
   - **Hint:** Use `f"({xnew:.2f}, {ynew:.2f})"` as seen in the 3D part of the code.

---

## 7. Common Mistakes & Pitfalls
1. **Degrees vs Radians:** Passing degrees directly to `np.sin()` will give nonsensical results.
2. **Matrix Sign Error:** Swapping the negative sign (putting it on the bottom sine instead of the top) will result in clockwise rotation instead of counter-clockwise.
3. **Axis Confusion:** Trying to use a 2D rotation matrix for a 3D point without adding the extra dimension.
4. **Origin Centering:** Being confused when the point moves in a huge arc because it was far from $(0,0)$.

---

## 8. Quick Revision Summary
- Rotation turns points around $(0,0)$.
- Formula: $x' = x \cos \theta - y \sin \theta, y' = x \sin \theta + y \cos \theta$.
- **Always** convert degrees to radians first.
- Rotation is a "Rigid Body Transformation" (size/shape don't change).
- In 3D, you must specify an axis (X, Y, or Z).
- Matrix for Z-axis: Cos/Sin in the $2 \times 2$ top-left, 1 in the $(3,3)$ position.
