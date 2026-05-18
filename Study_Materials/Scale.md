# 2D and 3D Scaling — Study Guide
> Source file: `Scale.py`

---

## 1. What Is This?
- Scaling is a transformation that changes the size of an object. It works by multiplying the coordinates of each point by a scaling factor ($sx, sy, sz$).
- **Real-world use case:** Zooming in/out on a digital map, resizing a photo in Photoshop, or making a character grow larger in a video game (power-ups).
- **Visual Output:** A original point (red) and its scaled version (also red in this code) are shown. A line connects them to show the expansion or contraction from the origin.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Scalar Multiplication | To increase/decrease coordinate values. | Multiplying a number by a factor to change its magnitude. |
| Scaling about Origin | The default behavior of this code. | This code scales points relative to $(0,0,0)$. Points further from the origin move more. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.dot` | To perform matrix-vector multiplication. | Calculates the product of the scaling matrix and the point vector. |
| `plt.grid()` | To help visualize the change in scale. | Draws grid lines on the plot to show coordinate values clearly. |

---

## 3. Core Math & Theory

### 2D Scaling Formula:
- $x' = x \cdot sx$
- $y' = y \cdot sy$

**Transformation Matrix (2D):**
| sx  0  0 |
| 0  sy  0 |
| 0  0   1 |

### 3D Scaling Formula:
- $x' = x \cdot sx$
- $y' = y \cdot sy$
- $z' = z \cdot sz$

**Transformation Matrix (3D):**
| sx  0   0   0 |
| 0   sy  0   0 |
| 0   0   sz  0 |
| 0   0   0   1 |

**Behavior Analysis:**
- If $s > 1$: The object gets larger (Enlargement).
- If $0 < s < 1$: The object gets smaller (Compression/Shrink).
- If $s = 1$: No change.
- If $s$ is negative: The object is reflected across the axis.

---

## 4. Code Breakdown

### Block 1: 2D Scaling Function
```python
def scalling_2d():
    x,y = map(int, input("Enter point (x y): ").split())
    sx,sy = map(int, input("Enter scalling factor (sx sy): ").split())

    point = np.array([[x],[y],[1]])
    scalling = np.array([[sx,0,0],[0,sy,0],[0,0,1]])

    result = np.dot(scalling,point)
    xnew,ynew = int(result[0][0]),int(result[1][0])

    plt.scatter(x, y, color="red")
    plt.text(x, y, f"({x},{y})")

    plt.scatter(xnew,ynew, color="red")
    plt.text(xnew,ynew,f"({xnew},{ynew})")

    plt.plot([x,xnew],[y,ynew])
    plt.title("2D scalling")
    plt.grid()
    plt.show()
```
**What this block does:**
- Requests a point and two scaling factors (one for X, one for Y).
- Creates a 3x3 scaling matrix.
- Calculates the new coordinates using `np.dot`.
- Plots the original and new points.

**Line-by-line explanation:**
- `scalling = np.array([[sx,0,0],[0,sy,0],[0,0,1]])` → The diagonal contains the scaling factors. The last row is for homogeneous consistency.
- `plt.plot([x,xnew],[y,ynew])` → Draws a line between the old and new point.

### Block 2: 3D Scaling Function
```python
def scalling_3d():
    x, y, z = map(int, input("Enter point (x y z): ").split())
    sx, sy, sz = map(int, input("Enter scalling factor (sx sy sz): ").split())

    point = np.array([[x], [y], [z], [1]])
    scalling = np.array([[sx, 0, 0, 0],
                         [0, sy, 0, 0],
                         [0, 0, sz, 0],
                         [0, 0, 0, 1]])
    ...
```
**What this block does:**
- Implements the 4x4 scaling matrix for 3D space.
- Provides a 3D visualization window.

---

## 5. Visual Output Description
- **Points:** Two red dots.
- **Effect:** If $sx$ and $sy$ are greater than 1, the new dot will be further from the origin than the original.
- **Direction:** The points move along a radial line starting from $(0,0)$.
- **Uniform vs. Non-uniform:** If $sx = sy$, it's uniform scaling (shape stays the same). If $sx \neq sy$, the object becomes distorted (stretched or squashed).

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Where is the "Fixed Point" in this code?
   - **Hint:** The Origin $(0,0,0)$. Scaling always happens relative to the origin unless translation is used.
2. What is Uniform Scaling?
   - **Hint:** When all scaling factors ($sx, sy, sz$) are equal.
3. What matrix represents a reflection across the Y-axis in 2D?
   - **Hint:** A scaling matrix with $sx = -1$ and $sy = 1$.

### Code Modification Questions
1. Modify the code to use `float` for scaling factors instead of `int`.
   - **Hint:** Change `map(int, ...)` to `map(float, ...)` in the input line.
2. How would you modify the code to scale only the X-axis?
   - **Hint:** Set $sy = 1$ and $sz = 1$.

### Conceptual / Tricky Questions
1. If a point is at $(0,0)$, what happens when you scale it by 100?
   - **Hint:** Nothing. $(0 \cdot 100, 0 \cdot 100) = (0,0)$. The origin is invariant under scaling.
2. What happens if $sx$ or $sy$ is 0?
   - **Hint:** The object collapses into a line (if one is 0) or a point (if both are 0).

---

## 7. Common Mistakes & Pitfalls
1. **Origin Drift:** Forgetting that scaling moves the object away from the origin. If you want to scale "in place," you need fixed-point scaling.
2. **Matrix Zeros:** Accidentally putting scaling factors in the translation column (the 3rd column) instead of the diagonal.
3. **Data Type Clipping:** Using `int()` on the result of a scale factor like 1.5, which will round down and give incorrect results.
4. **Negative Factors:** Being surprised when a negative scale factor flips the object to the other side of the axis.

---

## 8. Quick Revision Summary
- Scaling multiplies coordinates: $P' = S \cdot P$.
- Scaling factors are on the **main diagonal** of the matrix.
- $S > 1$ is enlargement; $S < 1$ is reduction.
- Scaling in this code is relative to the **Origin**.
- Uniform scaling preserves the aspect ratio.
