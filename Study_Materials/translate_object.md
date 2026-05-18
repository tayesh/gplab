# 3D Object Translation — Study Guide
> Source file: `translate_object.py`

---

## 1. What Is This?
- This technique applies translation to a complex 3D object (a cube) rather than just a single point. It demonstrates how to move an entire collection of vertices and edges simultaneously using matrix operations.
- **Real-world use case:** Moving a 3D model in a game engine (like Unity or Unreal), shifting an assembly in CAD software, or animating a moving object in a movie.
- **Visual Output:** The user will see two wireframe cubes in a 3D space: the original cube at the origin and the translated cube at its new position.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Vertices and Edges | To represent a 3D shape. | Vertices are points; edges are connections between them. |
| Vectorization | To translate all points at once. | Applying a transformation to a whole matrix of points instead of one by one in a loop. |
| Homogeneous Matrix | To move the entire object. | A 4x4 matrix that encodes the 3D shift for every vertex. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.hstack` | To convert 3D points to homogeneous coordinates. | Concatenates a column of 1s to the point matrix. |
| `np.transpose` (`.T`) | To align dimensions for multiplication. | Flips a matrix over its diagonal to match the $[4 \times 4] \cdot [4 \times N]$ requirement. |

---

## 3. Core Math & Theory

### The Transformation Process:
1. **Represent the Object:** The cube is defined as a matrix of vertices $P$ ($N \times 3$).
2. **Convert to Homogeneous:** Add a column of 1s to $P$ to make it $N \times 4$.
3. **Translation Matrix ($T$):**
| 1  0  0  tx |
| 0  1  0  ty |
| 0  0  1  tz |
| 0  0  0  1  |

4. **Multiplication:** $P'_{homo} = T \cdot P^T$.
5. **Revert to 3D:** Extract the first 3 rows of the result and transpose back to $N \times 3$.

**Why it works:** Multiplying the matrix $T$ by the whole point matrix effectively adds $tx$ to all X-coordinates, $ty$ to all Y-coordinates, and $tz$ to all Z-coordinates in one step.

---

## 4. Code Breakdown

### Block 1: Object Definition
```python
cube = np.array([[0,0,0],[1,0,0],
                 [1,1,0],[0,1,0],
                 [0,0,1],[1,0,1],
                 [1,1,1],[0,1,1]])

edges = [(0,1),(1,2),(2,3),(3,0),
         (4,5),(5,6),(6,7),(7,4),
         (0,4),(1,5),(2,6),(3,7)]
```
**What this block does:**
- Defines the 8 vertices of a unit cube.
- Defines 12 pairs of vertex indices that form the edges of the cube.

### Block 2: Translation Function
```python
def translate_object(points,tx,ty,tz):
    ones = np.ones((points.shape[0],1))
    homo_obj = np.hstack((points,ones))

    translate = np.array([[1,0,0,tx],[0,1,0,ty],[0,0,1,tz],[0,0,0,1]])

    result = np.dot(translate,homo_obj.T).T

    return result[:, :3]
```
**What this block does:**
- Converts the $N \times 3$ points into $N \times 4$ homogeneous coordinates using `np.hstack`.
- Multiplies the 4x4 translation matrix by the transposed point matrix.
- Slices the result to remove the homogeneous dimension and returns $N \times 3$ coordinates.

**Line-by-line explanation:**
- `np.ones((points.shape[0],1))` → Creates a column of 1s with the same number of rows as the points.
- `np.hstack(...)` → Horizontal stack: appends the 1s to the right of the point coordinates.
- `result[:, :3]` → Selects all rows but only the first three columns (x, y, z).

### Block 3: Plotting the Results
```python
for edge in edges:
    p1 = cube[edge[0]]
    p2 = cube[edge[1]]
    ax.plot([p1[0],p2[0]], [p1[1],p2[1]], [p1[2],p2[2]])

for edge in edges:
    p1 = translated_cube[edge[0]]
    p2 = translated_cube[edge[1]]
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], [p1[2], p2[2]])
```
**What this block does:**
- Iterates through the `edges` list.
- For each edge, it plots a line between the two corresponding vertices for both the original and the translated cube.

---

## 5. Visual Output Description
- **Shapes:** Two identical wireframe cubes.
- **Position:** One cube will usually be at the origin $(0,0,0)$. The other will be shifted by $(tx, ty, tz)$.
- **Axes:** X, Y, and Z axes are labeled.
- **Color:** By default, matplotlib cycles colors, so the cubes might be different colors (e.g., blue and orange).
- **Interactive:** The window allows rotating the 3D view to see the cubes from different angles.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Why do we need the `edges` list?
   - **Hint:** Points alone only show vertices; edges define the connectivity needed to draw a shape.
2. How does `np.hstack` assist in transformation?
   - **Hint:** It converts 3D Euclidean coordinates into homogeneous coordinates.
3. If $tx=5, ty=0, tz=0$, what happens to the cube?
   - **Hint:** It slides 5 units along the X-axis.

### Code Modification Questions
1. Change the code to translate a pyramid instead of a cube.
   - **Hint:** Update the `cube` (vertices) and `edges` arrays to represent a pyramid.
2. Draw the translated cube in a dashed line style.
   - **Hint:** Add `linestyle='--'` to the `ax.plot()` call for the translated object.

---

## 7. Common Mistakes & Pitfalls
1. **Shape Mismatch:** Trying to dot a $4 \times 4$ matrix with an $8 \times 3$ matrix (must transpose the point matrix first).
2. **Missing Edges:** Forgetting to update the `edges` list when changing the object shape.
3. **Axis Confusion:** In 3D, it's easy to forget which way X, Y, and Z point relative to the screen.
4. **Data Types:** Passing a string instead of an int to the translation function.

---

## 8. Quick Revision Summary
- To translate an object, apply the same translation matrix to every vertex.
- `np.hstack` is used to add the homogeneous '1'.
- Use `.T` (transpose) to make the matrix math work: `(Matrix * Points.T).T`.
- Wireframe rendering involves plotting lines between specific pairs of vertices (edges).
- Translation is a "Rigid Transformation" — it preserves the distance between all points.
