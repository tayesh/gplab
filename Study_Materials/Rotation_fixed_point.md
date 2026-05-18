# Rotation About a Fixed Point (Points) — Study Guide
> Source file: `Rotation_fixed_point.py`

---

## 1. What Is This?
- This guide focuses on rotating individual points (in both 2D and 3D) around an arbitrary pivot point. It is the mathematical foundation for more complex object rotations.
- **Real-world use case:** Simulating a swing's path, calculating the position of a satellite relative to a ground station, or animating a pendulum.
- **Visual Output:**
  - **2D:** Points $P$, $P'$, and Fixed point $F$. Lines connect $F-P$ and $F-P'$ to show the angle.
  - **3D:** Similar view in 3D space.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Vector Subtraction | To find relative position. | $P - F$ gives the vector from the pivot to the point. |
| Polar Coordinates | Theoretical basis. | Rotation is essentially adding to the angle component of a polar coordinate. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `plt.text()` | Clarity. | Used to label points so the student knows which is the original and which is the result. |
| `plt.grid()` | Measurement. | Helps visualize the distance from the pivot to the points. |

---

## 3. Core Math & Theory

### The 2D Composite Matrix:
$M = T(fx, fy) \cdot R(\theta) \cdot T(-fx, -fy)$

| 1  0  fx |   | cos θ  -sin θ  0 |   | 1  0  -fx |
| 0  1  fy | · | sin θ   cos θ  0 | · | 0  1  -fy |
| 0  0  1  |   |  0       0     1 |   | 0  0   1  |

### Step-by-step Transformation:
1. $x_{rel} = x - fx$
2. $y_{rel} = y - fy$
3. $x'_{rel} = x_{rel} \cos \theta - y_{rel} \sin \theta$
4. $y'_{rel} = x_{rel} \sin \theta + y_{rel} \cos \theta$
5. $x_{new} = x'_{rel} + fx$
6. $y_{new} = y'_{rel} + fy$

---

## 4. Code Breakdown

### Block 1: 2D Fixed Point Rotation Logic
```python
def rotation_2d_fixed():
    ...
    translate1 = np.array([[1,0,-fx],[0,1,-fy],[0,0,1]])
    Rz = np.array([[np.cos(theta_rad), -np.sin(theta_rad), 0],
                   [np.sin(theta_rad),  np.cos(theta_rad), 0],
                   [0,0,1]])
    translate2 = np.array([[1,0,fx],[0,1,fy],[0,0,1]])

    temp1 = np.dot(translate1, point)
    temp2 = np.dot(Rz, temp1)
    result = np.dot(translate2, temp2)
    ...
```
**What this block does:**
- Demonstrates the pure matrix approach to fixed-point rotation.
- Each logical step (Move to origin, Spin, Move back) is its own matrix.

**Line-by-line explanation:**
- `plt.plot([fx, x], [fy, y])` → Draws a line from the pivot to the original point.
- `plt.plot([fx, xnew], [fy, ynew])` → Draws a line from the pivot to the new point.
- **Important:** If the code is correct, these two lines should be the exact same length!

### Block 2: 3D Fixed Point Rotation
- Extends the logic to 4x4 matrices.
- Focuses on rotation about the Z-axis (meaning depth $z$ only changes if the pivot $fz$ is different from the point's $z$).

---

## 5. Visual Output Description
- **Color Coding:** 
  - Red: Original Point $P$
  - Green: Fixed Point $F$
  - Blue: Rotated Point $P'$
- **Lines:** You will see a "V" shape formed by the two lines meeting at the Green point. The angle of this "V" is exactly the angle $\theta$ entered by the user.
- **Labels:** Coordinates are shown with decimals (e.g., $P'(12.45, 8.92)$).

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. What property is preserved in fixed-point rotation?
   - **Hint:** The distance between the fixed point and the rotating point (Radial Distance).
2. How do you rotate a point about $(2, 3)$ by $180^\circ$?
   - **Hint:** $\cos 180 = -1, \sin 180 = 0$. The relative point $(x-2, y-3)$ becomes $(-(x-2), -(y-3))$.
3. Can you combine Scaling and Rotation into one fixed-point matrix?
   - **Hint:** Yes, by multiplying $T \cdot R \cdot S \cdot T^{-1}$.

### Code Modification Questions
1. Modify the code to display the distance from $F$ to $P$ on the plot.
   - **Hint:** Use `np.sqrt((x-fx)**2 + (y-fy)**2)` and `plt.text`.
2. Change the color of the line to 'dashed' style.
   - **Hint:** Add `linestyle='--'` to the `plt.plot` calls.

---

## 7. Common Mistakes & Pitfalls
1. **Wrong Sign for Translation:** Students often use $+fx$ for the first step, which moves the point *away* from the origin instead of towards it.
2. **Radians Confusion:** Inputting 45 and getting a weird result because the computer thinks it's 45 radians (~2500 degrees).
3. **Matrix Order:** $T_1 \cdot R \cdot T_2$ vs $T_2 \cdot R \cdot T_1$.
4. **Forgetting `.2f`:** In rotation, results are almost always floating-point numbers. Forgetting to format them makes the plot labels very messy.

---

## 8. Quick Revision Summary
- Fixed-point rotation = **Pivot-centered movement**.
- Uses the **Translate-Rotate-Translate** sandwich.
- Pivot point $F$ is the only point that doesn't move.
- Length of vector $F \rightarrow P$ is constant.
- Uses `np.radians` and `np.dot`.
- 3D version requires 4x4 matrices even if only rotating in the XY plane.
