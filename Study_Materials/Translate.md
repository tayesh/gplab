# 2D and 3D Translation — Study Guide
> Source file: `Translate.py`

---

## 1. What Is This?
- Translation is a geometric transformation that moves every point of a figure or a space by the same distance in a given direction. In computer graphics, it is used to reposition objects within a coordinate system without changing their shape, size, or orientation.
- **Real-world use case:** Moving a character in a 2D/3D game, shifting a window in a GUI, or placing components in a CAD (Computer-Aided Design) model.
- **Visual Output:** The user will see an original point (red) and its translated version (blue) connected by a line, showing the path of movement in either a 2D plane or 3D space.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Matrix Multiplication | To apply the translation matrix to the point vector. | Multiplying a transformation matrix by a coordinate vector to find the new position. |
| Homogeneous Coordinates | To allow translation (a linear shift) to be expressed as a matrix multiplication. | Adding a dummy dimension (1) to vectors to enable 3x3 (2D) or 4x4 (3D) transformation matrices. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `numpy` | For efficient matrix and vector operations. | A powerful library for numerical computing and array manipulations. |
| `matplotlib.pyplot` | To visualize the points and the translation effect. | A plotting library used to create 2D and 3D graphs and visualizations. |

---

## 3. Core Math & Theory

### 2D Translation Formula:
- $x' = x + tx$
- $y' = y + ty$

**Transformation Matrix (2D):**
| 1  0  tx |
| 0  1  ty |
| 0  0  1  |

### 3D Translation Formula:
- $x' = x + tx$
- $y' = y + ty$
- $z' = z + tz$

**Transformation Matrix (3D):**
| 1  0  0  tx |
| 0  1  0  ty |
| 0  0  1  tz |
| 0  0  0  1  |

**Step-by-step Transformation:**
1. Represent the point as a column vector $[x, y, 1]^T$ or $[x, y, z, 1]^T$.
2. Multiply the translation matrix by the point vector.
3. The resulting vector contains the new coordinates $(x', y')$ or $(x', y', z')$.

---

## 4. Code Breakdown

### Block 1: 2D Translation Function
```python
def translation_2D():
    x, y = map(int, input("Enter point (x y):").split())
    tx, ty = map(int, input("Enter translation factor (tx ty): ").split())

    point = np.array([[x],[y],[1]])
    translate = np.array([[1,0,tx],[0,1,ty],[0,0,1]])

    result = np.dot(translate,point)
    xnew, ynew = int(result[0][0]),int(result[1][0])

    plt.scatter(x,y,color="red")
    plt.text(x,y,f"p({x},{y})")

    plt.scatter(xnew, ynew, color="blue")
    plt.text(xnew, ynew, f"p'({xnew},{ynew})")

    plt.plot([x,xnew],[y,ynew])
    plt.title("2D translation")
    plt.grid()
    plt.show()
```
**What this block does:**
- Takes user input for a 2D point and translation offsets.
- Constructs the point vector and 3x3 translation matrix.
- Performs matrix multiplication to find the new coordinates.
- Plots both points and a connecting line on a 2D grid.

**Line-by-line explanation:**
- `point = np.array([[x],[y],[1]])` → Creates a column vector using homogeneous coordinates.
- `translate = np.array([[1,0,tx],[0,1,ty],[0,0,1]])` → Defines the 2D translation matrix.
- `result = np.dot(translate,point)` → Multiplies the matrix and vector.
- `plt.scatter(...)` → Plots individual points as dots.

**Key functions used:**
| Function | Parameters | What It Does |
|---|---|---|
| `np.dot()` | matrix_a, matrix_b | Performs matrix multiplication. |
| `plt.scatter()` | x, y, color | Plots a point at (x, y). |
| `plt.text()` | x, y, string | Displays text at the specified coordinates. |

### Block 2: 3D Translation Function
```python
def translation_3D():
    x,y,z = map(int, input("Enter point (x y z): ").split())
    tx,ty,tz = map(int, input("Enter translation factor (tx ty tz): ").split())

    point = np.array([[x],[y],[z],[1]])
    translate = np.array([[1,0,0,tx],[0,1,0,ty],[0,0,1,tz],[0,0,0,1]])

    result = np.dot(translate,point)
    xnew, ynew, znew = int(result[0][0]),int(result[1][0]),int(result[2][0])

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")

    ax.scatter(x, y, z, color="red")
    ax.text(x, y, z, f"p({x},{y},{z})")

    ax.scatter(xnew, ynew, znew, color="blue")
    ax.text(xnew,ynew,znew,f"p'({xnew},{ynew},{znew})")

    ax.plot([x,xnew],[y,ynew],[z,znew])
    ax.set_title("3D Translation")
    plt.grid()
    plt.show()
```
**What this block does:**
- Similar to the 2D version but handles three dimensions (x, y, z).
- Uses a 4x4 translation matrix.
- Utilizes `mpl_toolkits.mplot3d` (implicitly via `projection="3d"`) for 3D visualization.

---

## 5. Visual Output Description
- **Window:** A Matplotlib window showing a coordinate grid.
- **Points:** The original point is red, and the translated point is blue.
- **Connection:** A solid line connects the original and new positions, representing the translation vector.
- **Labels:** Each point is labeled with its coordinates (e.g., $p(2,3)$ and $p'(5,7)$).
- **Transformation:** If $tx$ and $ty$ are positive, the point moves right and up. If negative, it moves left and down.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Why do we use a 3x3 matrix for a 2D translation instead of 2x2?
   - **Hint:** To represent translation (addition) as matrix multiplication using homogeneous coordinates.
2. What happens to the shape of an object after translation?
   - **Hint:** Nothing; translation is a rigid-body transformation that preserves shape and size.
3. Define the translation vector in this code.
   - **Hint:** It is the vector $[tx, ty, tz]^T$ that represents the displacement.

### Code Modification Questions
1. Modify the code to handle multiple points at once.
   - **Hint:** Pass a matrix of points where each column is a point, then multiply by the translation matrix.
2. Change the color of the translated point to green.
   - **Hint:** Change `color="blue"` to `color="green"` in the `plt.scatter()` call.

### Conceptual / Tricky Questions
1. Is translation commutative? (Does Order(T1, T2) == Order(T2, T1)?)
   - **Hint:** Yes, translation followed by translation is additive and commutative.
2. What is the identity matrix for translation?
   - **Hint:** A matrix where $tx=0, ty=0, tz=0$ (the standard identity matrix).

---

## 7. Common Mistakes & Pitfalls
1. **Matrix Dimensions:** Forgetting to add the '1' to the point vector (homogeneous coordinates), causing a dimension mismatch error in `np.dot`.
2. **Incorrect Matrix Order:** Multiplying `point * translate` instead of `translate * point` (for column vectors).
3. **Integer Division:** If scaling or other operations are added later, using `int()` on the result might lose precision.
4. **Input Errors:** Entering coordinates without spaces (e.g., "10,20" instead of "10 20").

---

## 8. Quick Revision Summary
- Translation shifts an object by adding offsets $(tx, ty, tz)$.
- It uses homogeneous coordinates to allow matrix-based operations.
- The diagonal of the translation matrix is always 1s.
- Translation does not rotate or resize the object.
- The formula is $P' = T \cdot P$.
- In Matplotlib, 3D plotting requires `projection="3d"`.
