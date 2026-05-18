# Camera (Perspective) Projection — Study Guide
> Source file: `Camera projection.py`

---

## 1. What Is This?
- Camera projection (or Perspective Projection) simulates how a real-world camera or the human eye captures a 3D scene onto a 2D surface. Unlike parallel projections, objects further away appear smaller.
- **Real-world use case:** This is the foundation of ALL modern 3D gaming (Call of Duty, GTA, etc.), VR, and movie CGI.
- **Visual Output:** A single 2D point (pixel) on a "screen" representing its position in the image.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Perspective Division | To simulate depth. | Dividing $X$ and $Y$ by $Z$. As $Z$ increases, the result decreases. |
| World vs Camera Space | Coordination. | The "World" is where objects live; "Camera Space" is where the camera is the center. |
| Intrinsic Matrix ($K$) | Hardware simulation. | A matrix that defines focal length and the center of the image (principal point). |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.linalg.norm` | (Optional) Distance. | Used to find the distance from the camera to the point. |

---

## 3. Core Math & Theory

### The Pipeline:
1. **Camera Transformation:** Move the point relative to the camera position ($C$) and orientation ($R$).
   - $P_c = R \cdot (P_w - C)$
2. **Perspective Division:** Project 3D to Normalized 2D.
   - $x = X_c / Z_c$
   - $y = Y_c / Z_c$
3. **Screen Mapping:** Convert to pixels using focal length ($f$) and principal point $(c_x, c_y)$.
   - $u = f_x \cdot x + c_x$
   - $v = f_y \cdot y + c_y$

**The Intrinsic Matrix ($K$):**
| fx  0   cx |
| 0   fy  cy |
| 0   0   1  |

---

## 4. Code Breakdown

### Block 1: Coordinate Transformation
```python
Pw = np.array([[2], [1], [5]])  # Point in World
C = np.array([[1], [1], [1]])   # Camera Position
...
Pc = np.dot(Rz, (Pw-C))         # Point in Camera Space
```
**What this block does:**
- Translates the world point so that the camera is at $(0,0,0)$ (`Pw - C`).
- Rotates the world so the camera is facing the "correct" way (`np.dot(Rz, ...)`).

### Block 2: Perspective Division
```python
X, Y, Z = Pc[0][0], Pc[1][0], Pc[2][0]
x = X/Z
y = Y/Z
```
**What this block does:**
- This is the "Magic of Perspective." 
- Dividing by $Z$ ensures that points further away ($Z \uparrow$) move closer to the center of the image.

### Block 3: Pixel Mapping
```python
fx, fy = 800, 800
cx, cy = 320, 240
u = fx*x+cx
v = fy*y+cy
```
**What this block does:**
- Scales the normalized coordinates to a typical image size (e.g., $640 \times 480$ pixels).
- $(cx, cy)$ is the "Principal Point," usually the center of the screen.

---

## 5. Visual Output Description
- **Screen:** A plot representing an image sensor.
- **Red Dot:** The projected pixel position.
- **Blue Dot:** The Principal Point (center of the "lens").
- **Observation:** If the world point moves further away (increase $P_w[2]$), the red dot will move closer to the blue dot.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. What happens if $Z=0$ in the perspective projection?
   - **Hint:** Division by zero error! In graphics, this point is behind or on the camera lens and is usually "clipped."
2. What is the role of the focal length $f_x$?
   - **Hint:** It acts as a "Zoom" factor. Larger $f$ means a smaller field of view (zoomed in).
3. Why do we subtract $C$ from $P_w$?
   - **Hint:** To find the position of the point relative to the camera.

### Code Modification Questions
1. Modify the code to handle a camera positioned at $(0, 0, 0)$.
   - **Hint:** Set `C = np.array([[0], [0], [0]])`.
2. Change the principal point to $(0, 0)$.
   - **Hint:** Set `cx = 0, cy = 0`. The projection will now be centered on the origin.

---

## 7. Common Mistakes & Pitfalls
1. **Dividing by World Z:** You must divide by the **Camera-space Z** after rotation/translation, not the raw World Z.
2. **Units:** Forgetting that $u$ and $v$ are in pixels, while $X, Y, Z$ are in world units (meters/feet).
3. **Orientation:** Getting the rotation matrix wrong so the camera looks the wrong way.
4. **Principal Point:** Forgetting that screen coordinates $(0,0)$ are usually the top-left, not the center.

---

## 8. Quick Revision Summary
- Perspective Projection = **Reality Simulation**.
- Key step: **Divide by Z**.
- Pipeline: World $\rightarrow$ Camera $\rightarrow$ Normalized $\rightarrow$ Pixel.
- $f$ (Focal length) controls zoom.
- $(cx, cy)$ (Principal Point) is the image center.
- Farther objects are smaller because of the $1/Z$ factor.
