# Scaling About a Fixed Point — Study Guide
> Source file: `Scale_fixed_point.py`

---

## 1. What Is This?
- Scaling about a fixed point is a technique where an object is resized relative to a specific coordinate $(fx, fy, fz)$ instead of the origin $(0,0,0)$. This ensures that the fixed point remains at the exact same position after the transformation.
- **Real-world use case:** Zooming in on a specific part of an image (like a cursor position) or resizing a 3D model around its center of mass.
- **Visual Output:** The original point (red), the fixed point (blue), and the scaled point (green) are shown. A line connects them, showing how the point "pushed away" or "pulled towards" the fixed point.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Composite Transformation | To perform scaling about a non-origin point. | Combining multiple simple transformations (Translate, Scale, Translate) into one sequence. |
| Relative Motion | To understand the "Translate to Origin" step. | Shifting the coordinate system so the fixed point temporarily becomes $(0,0)$. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.dot` | To chain the three transformation matrices. | Calculating the final position by applying each matrix in sequence. |
| `plt.scatter` | To mark the fixed point distinctly. | Visualizing the "pivot" of the transformation in a different color. |

---

## 3. Core Math & Theory

### The "Translate-Scale-Translate" (TST) Sequence:
To scale a point $P$ about a fixed point $F$ by factors $S$:
1. **Translate the Fixed Point to the Origin:** $T(-F)$
2. **Perform Scaling at the Origin:** $S$
3. **Translate back to the original position:** $T(F)$

**The Composite Formula:**
$P' = T(F) \cdot S \cdot T(-F) \cdot P$

**Transformation Matrices (2D Example):**
$T(-F) = \begin{vmatrix} 1 & 0 & -fx \\ 0 & 1 & -fy \\ 0 & 0 & 1 \end{vmatrix}$ , $S = \begin{vmatrix} sx & 0 & 0 \\ 0 & sy & 0 \\ 0 & 0 & 1 \end{vmatrix}$ , $T(F) = \begin{vmatrix} 1 & 0 & fx \\ 0 & 1 & fy \\ 0 & 0 & 1 \end{vmatrix}$

---

## 4. Code Breakdown

### Block 1: 2D Fixed Point Scaling
```python
def scalling_2D_fixed():
    x, y = map(int, input("Enter point (x y): ").split())
    fx, fy = map(int, input("Enter fixed point (fx fy): ").split())
    sx, sy = map(int, input("Enter scaling factor (sx sy): ").split())

    point = np.array([[x],[y],[1]])

    translate1 = np.array([[1,0,-fx],[0,1,-fy],[0,0,1]])
    scale = np.array([[sx,0,0],[0,sy,0],[0,0,1]])
    translate2 = np.array([[1,0,fx],[0,1,fy],[0,0,1]])

    temp1 = np.dot(translate1,point)
    temp2 = np.dot(scale,temp1)
    result = np.dot(translate2,temp2)
    xnew, ynew = int(result[0][0]),int(result[1][0])
    ...
```
**What this block does:**
- Implements the TST sequence step-by-step.
- Defines three separate matrices for each step of the composite transformation.
- Calculates intermediate results (`temp1`, `temp2`) before the final `result`.

**Line-by-line explanation:**
- `translate1` → Moves the point relative to the fixed point $(x-fx, y-fy)$.
- `temp1 = np.dot(...)` → The point is now in a "local" space where the fixed point is the origin.
- `temp2 = np.dot(scale, temp1)` → Scaling happens here relative to $(0,0)$ in local space.
- `result = np.dot(translate2, temp2)` → Adds $fx, fy$ back to the coordinates to return to "world" space.

---

## 5. Visual Output Description
- **Points:** Red (original), Blue (Fixed Pivot), Green (New).
- **Line:** Connects the Blue pivot to the Red point and then to the Green point.
- **Effect:** Notice that the Blue point (Fixed Point) never moves. If the scale factor is 2, the Green point will be twice as far from the Blue point as the Red point was.
- **Title:** Clearly labeled as "Scaling about fixed point in 2d/3d".

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Why can't we just use a scaling matrix alone for this?
   - **Hint:** A standard scaling matrix always scales relative to $(0,0)$. To scale relative to $(fx, fy)$, we must temporarily move $(fx, fy)$ to $(0,0)$.
2. What is the order of matrices if we want to combine them into one single matrix $M$?
   - **Hint:** $M = T_2 \cdot S \cdot T_1$. (Read right to left: $T_1$ is applied first).
3. What happens if the fixed point is $(0,0)$?
   - **Hint:** The translation matrices become identity matrices, and it becomes standard scaling.

### Code Modification Questions
1. Modify the code to calculate the composite matrix $M$ first, then multiply by the point.
   - **Hint:** `M = np.dot(translate2, np.dot(scale, translate1))` then `result = np.dot(M, point)`.
2. Change the 3D function to accept floating-point scaling factors.
   - **Hint:** Use `map(float, input().split())`.

---

## 7. Common Mistakes & Pitfalls
1. **Wrong Sign in Translation:** Using $+fx$ in the first translation and $-fx$ in the second (they should be swapped).
2. **Multiplication Order:** Doing $T_1 \cdot S \cdot T_2$ instead of $T_2 \cdot S \cdot T_1$.
3. **Integer Clipping:** Using `int()` too early in the calculation, causing rounding errors in the intermediate `temp` steps.
4. **Incorrect Matrix Shape:** Forgetting the homogeneous 4th dimension in 3D (4x4 matrix).

---

## 8. Quick Revision Summary
- Goal: Scale relative to an arbitrary point $F$.
- Procedure: **Shift** (to origin) $\rightarrow$ **Scale** $\rightarrow$ **Un-shift** (back to position).
- Fixed point coordinates are constant before and after.
- Mathematical sequence: $P' = T_{back} \cdot S \cdot T_{to\_origin} \cdot P$.
- Visualization: Use `plt.scatter` to highlight the pivot point.
