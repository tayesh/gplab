# Line Intersection (Point-Normal Form) — Study Guide
> Source file: `line intersection.py`

---

## 1. What Is This?
- This script finds the intersection point of two lines defined in their "Point-Normal" form. A line is defined by a point $P$ it passes through and a vector $N$ that is perpendicular (normal) to the line.
- **Real-world use case:** Collision detection in games (did the bullet hit the wall?), ray tracing (finding where a light ray hits a surface), and clipping algorithms (Sutherland-Hodgman).
- **Visual Output:** Two lines (red and blue) and a green dot representing their intersection point on a 2D Cartesian plane.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Normal Vector | To define line direction. | A vector perpendicular to the line. If $N = (a, b)$, the line direction is $(-b, a)$. |
| Dot Product | To build the equation. | $N \cdot P = const$. This is the standard form $ax + by = c$. |
| Linear Systems | To find the intersection. | Solving two equations with two unknowns ($x$ and $y$). |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.linalg.solve` | Efficiency. | A NumPy function that solves the matrix equation $Ax = C$. |
| `np.linspace` | Visualization. | Creates a range of numbers to generate points along the line for plotting. |

---

## 3. Core Math & Theory

### Point-Normal Equation:
For a line with normal $N = [n_x, n_y]$ passing through point $P = [p_x, p_y]$:
$n_x \cdot x + n_y \cdot y = n_x \cdot p_x + n_y \cdot p_y$
This is equivalent to: $ax + by = c$, where $a=n_x, b=n_y,$ and $c = N \cdot P$.

### Solving for Two Lines:
We have:
1. $a_1 x + b_1 y = c_1$
2. $a_2 x + b_2 y = c_2$

In Matrix Form ($Ax = C$):
$\begin{vmatrix} a_1 & b_1 \\ a_2 & b_2 \end{vmatrix} \begin{vmatrix} x \\ y \end{vmatrix} = \begin{vmatrix} c_1 \\ c_2 \end{vmatrix}$

**Intersection exists** if the determinant of $A$ is non-zero (i.e., lines are not parallel).

---

## 4. Code Breakdown

### Block 1: Setup and Matrix Construction
```python
A = np.array([
    [n1[0],n1[1]],
    [n2[0],n2[1]]
])

C = np.array([np.dot(n1,p1),np.dot(n2,p2)])
```
**What this block does:**
- $A$ stores the normal vectors (coefficients $a, b$).
- $C$ stores the dot products (constants $c$).

### Block 2: Solving the System
```python
try:
    intersection = np.linalg.solve(A,C)
except:
    intersection = None
```
**What this block does:**
- Attempts to find the $(x, y)$ that satisfies both equations.
- The `try-except` block handles the case where lines are parallel (where `solve` would throw an error).

### Block 3: Plotting the Lines
```python
t = np.linspace(-5,5,100)
x1 = p1 + np.array([-n1[1],n1[0]])*t
```
**What this block does:**
- Draws the line by starting at point $P$ and moving along the direction vector $[-n_y, n_x]$ for various values of $t$.

---

## 5. Visual Output Description
- **Lines:** One Red, one Blue.
- **Point:** A Green dot at the intersection.
- **Axes:** Gray lines for $X=0$ and $Y=0$.
- **Observation:** If the normals are nearly identical, the lines will look parallel and the intersection will be far off-screen or non-existent.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. If $N = [1, 0]$, what kind of line is it?
   - **Hint:** The normal is horizontal (along X), so the line must be vertical (parallel to Y).
2. What happens if the determinant of matrix $A$ is zero?
   - **Hint:** The lines are parallel or coincident; they never intersect (or intersect everywhere).
3. Convert the line $y = 2x + 5$ to point-normal form.
   - **Hint:** $-2x + 1y = 5$. Normal $N = [-2, 1]$, Point $P = [0, 5]$.

### Code Modification Questions
1. Modify the code to handle 3D line-plane intersection.
   - **Hint:** $A$ would be a $3 \times 3$ matrix if finding the intersection of 3 planes.
2. Print a message "Lines are parallel" if no intersection is found.
   - **Hint:** Add `print("Lines are parallel")` in the `except` block.

---

## 7. Common Mistakes & Pitfalls
1. **Normal vs Direction:** Confusing the normal vector (perpendicular) with the direction vector (parallel).
2. **Matrix Order:** Putting $P$ in the matrix $A$ instead of the normals $N$.
3. **Division by Zero:** Not using a `try-except` or checking the determinant before solving.
4. **Plotting Range:** If the intersection is at $(100, 100)$, a `linspace` from $-5$ to $5$ won't show it.

---

## 8. Quick Revision Summary
- Point-Normal Equation: $N \cdot ([x,y] - P) = 0$.
- Matrix $A$ contains normals; Vector $C$ contains $N \cdot P$.
- `np.linalg.solve(A, C)` finds the intersection.
- If lines are parallel, the system has no unique solution.
- Direction of a line with normal $(n_x, n_y)$ is $(-n_y, n_x)$.
