# Vector Math with PyQt5 GUI — Study Guide
> Source file: `Hidden_surface/Vector Operation.py`

---

## 1. What Is This?
- This script demonstrates vector addition and subtraction in a 2D plane, but instead of using a standard Matplotlib window, it embeds the plot inside a **PyQt5** graphical user interface.
- **Real-world use case:** Building professional graphics software (like Maya, Blender, or custom CAD tools) where you need a complex UI (buttons, menus) alongside the 3D view.
- **Visual Output:** A desktop window with a title "Vector Addition," showing four colored arrows (Vectors A, B, and their sum/difference) on a grid.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Vector Addition | Core math. | $A + B$ is the "net" vector from start of A to end of B. |
| Vector Subtraction | Core math. | $A - B$ points from the tip of B to the tip of A. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `PyQt5` | UI Framework. | A set of Python bindings for the Qt application framework used for desktop apps. |
| `Canvas (FigureCanvasQTAgg)` | Integration. | A bridge that allows Matplotlib plots to be displayed as a PyQt widget. |
| `QVBoxLayout` | Layout Management. | Automatically sizes and positions elements inside the window. |

---

## 3. Core Math & Theory

### The Vector Logic:
- Vector A: $(3, 4)$
- Vector B: $(-2, 1)$
- **Resultant R (Sum):** $(3-2, 4+1) = (1, 5)$
- **Difference S:** $(3-(-2), 4-1) = (5, 3)$

### The GUI Lifecycle:
1. **App Instance:** Create the `QApplication`.
2. **Container:** Create a `QWidget` (the window).
3. **Bridge:** Create a Matplotlib `Figure` and wrap it in a `Canvas`.
4. **Layout:** Add the canvas to the layout and set the layout for the window.
5. **Drawing:** Perform the standard Matplotlib `add_subplot` and `quiver` calls.
6. **Execution:** Show the window and start the `app.exec_()` loop.

---

## 4. Code Breakdown

### Block 1: PyQt Initialization
```python
app = QApplication(sys.argv)
window = QWidget()
fig = Figure()
canvas = Canvas(fig)
layout = QVBoxLayout()
layout.addWidget(canvas)
window.setLayout(layout)
```
**What this block does:**
- Sets up the "plumbing" for a desktop application.
- Creates a blank window and prepares it to hold a graph.

### Block 2: Vector Arithmetic
```python
A = np.array([3,4])
B = np.array([-2,1])
R = A+B
S = A-B
```
**What this block does:**
- Uses NumPy's element-wise operations to calculate the sum and difference vectors.

### Block 3: Plotting with Quiver
```python
for v,c,name in [(A,"b","A"),(B,"g","B"),(R,"r","R"),(S,"y","S")]:
    ax.quiver(0,0,v[0],v[1],angles="xy",scale_units="xy",scale=1,color=c)
```
**What this block does:**
- Draws the vectors as arrows.
- `angles="xy", scale_units="xy", scale=1` → These settings are vital in 2D to ensure the arrow's length and angle exactly match the coordinate values (e.g., $(3,4)$ actually points to coordinate $3$ on X and $4$ on Y).

---

## 5. Visual Output Description
- **Vector A (Blue):** Points right and up.
- **Vector B (Green):** Points left and up.
- **Vector R (Red):** The combined movement.
- **Vector S (Yellow):** The difference.
- **Labels:** Each arrow tip is labeled with its name and coordinate (e.g., `A(3,4)`).

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Why do we need `FigureCanvasQTAgg`?
   - **Hint:** Matplotlib by itself creates its own window; this class allows it to behave like a standard PyQt widget instead.
2. What does `app.exec_()` do?
   - **Hint:** It starts the "event loop," keeping the window open and listening for clicks or closes.
3. What is the difference between `ax.plot` and `ax.quiver`?
   - **Hint:** `plot` draws lines between points; `quiver` draws directed arrows.

### Code Modification Questions
1. Change the background color of the plot to light gray.
   - **Hint:** `ax.set_facecolor('lightgray')` and `canvas.draw()`.
2. Add a button below the graph using `QPushButton`.
   - **Hint:** Create the button and use `layout.addWidget(button)`.

---

## 7. Common Mistakes & Pitfalls
1. **Missing `canvas.draw()`:** In GUI embedding, the plot might not show up unless you explicitly tell the canvas to refresh.
2. **Scale Misalignment:** Forgetting `scale=1` in `quiver`, which makes the arrows appear much shorter or longer than their actual coordinates.
3. **Import Errors:** Forgetting to install or import `PyQt5`.
4. **App Loop:** Forgetting `sys.exit(app.exec_())`, which causes the window to close immediately after opening.

---

## 8. Quick Revision Summary
- This script combines **GUI Development** with **Computer Graphics**.
- **PyQt5** manages the window; **Matplotlib** manages the math and drawing.
- **Quiver** is used for 2D vectors.
- Vectors are added and subtracted using NumPy arrays.
- The `canvas` acts as the interface between the math and the UI.
- Use `ax.axhline` and `ax.axvline` to draw the axes clearly through $(0,0)$.
