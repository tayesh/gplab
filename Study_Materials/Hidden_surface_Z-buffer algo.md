# Z-Buffer (Depth Buffer) Algorithm — Study Guide
> Source file: `Hidden_surface/Z-buffer algo.py`

---

## 1. What Is This?
- The Z-buffer algorithm is the industry-standard method for hidden surface removal. It works at the pixel level, keeping track of the depth ($Z$ value) of the closest object seen so far for every single pixel on the screen.
- **Real-world use case:** Used by every modern GPU (Nvidia, AMD) and 3D API (OpenGL, DirectX, Vulkan) to render billions of triangles per second.
- **Visual Output:** A $100 \times 100$ image showing overlapping colored rectangles. The algorithm ensures the correct "depth stacking" regardless of the order in which shapes are defined.

---

## 2. Background Knowledge Required

### Mathematics
| Concept | Why It's Needed | Brief Explanation |
|---|---|---|
| Buffer (2D Array) | Storage. | A grid of values (like a spreadsheet) where each cell corresponds to a pixel. |
| Infinity | Initialization. | The depth buffer starts at "Infinity" so that any real object will be closer. |

### Python / Libraries
| Library/Function | Why It's Needed | Brief Explanation |
|---|---|---|
| `np.full()` | Initialization. | Creates an array of a specific size filled with a default value (e.g., 255 for white, 'inf' for depth). |
| `plt.imshow()` | Visualization. | Displays a 2D array of colors as an image. |

---

## 3. Core Math & Theory

### The Two Buffers:
1. **Color Buffer:** Stores the RGB color of each pixel $[R, G, B]$.
2. **Z-Buffer:** Stores the $Z$ (depth) value of each pixel.

### The Logic (Per Pixel):
When a new pixel is processed at $(x, y)$ with depth $D$ and color $C$:
- **IF** $D < Z\_Buffer[x, y]$:
  - The new pixel is *closer* than whatever was there before.
  - Update $Z\_Buffer[x, y] = D$
  - Update $Color\_Buffer[x, y] = C$
- **ELSE:**
  - The new pixel is hidden behind something else. Do nothing.

---

## 4. Code Breakdown

### Block 1: Buffer Initialization
```python
width, height = 100, 100
color_buffer = np.full((height,width,3),255,dtype = np.uint8)
z_buffer = np.full((height,width),float('inf'))
```
**What this block does:**
- Creates a $100 \times 100$ white background (`255`).
- Creates a depth buffer where every pixel starts at "Infinite" distance.

### Block 2: The Core Draw Loop
```python
for x in range(x1,x2):
    for y in range(y1,y2):
        if d < z_buffer[y, x]:
            z_buffer[y,x] = d
            color_buffer[y,x] = c
```
**What this block does:**
- This is the heart of the algorithm.
- For every pixel in a shape, it performs the **Depth Test** (`if d < z_buffer`).
- Only if the test passes does it write to the buffers.

---

## 5. Visual Output Description
- **Image:** A $100 \times 100$ pixel plot.
- **Colors:** Red, Blue, and Green rectangles.
- **Observation:** Notice that even if the Red rectangle is defined first in the list, if its depth value `d` is smaller (closer) than the Green one, it will appear on top.
- **Order Independence:** Unlike the Painter's algorithm, you can shuffle the `shapes` list and the output will remain identical.

---

## 6. Predicted Lab Exam Questions

### Theory Questions
1. Why is Z-buffer generally preferred over Painter's algorithm?
   - **Hint:** It handles complex intersecting surfaces and cyclic overlaps perfectly, and it doesn't require sorting the objects.
2. What happens if two objects have the exact same depth?
   - **Hint:** "Z-fighting" occurs, where pixels from both objects flicker or overlap randomly.
3. How much memory does a Z-buffer require for a $1920 \times 1080$ screen?
   - **Hint:** Approximately $1920 \times 1080 \times 4$ bytes (if using 32-bit floats), which is about 8MB.

### Code Modification Questions
1. Change the background color to black.
   - **Hint:** Change `np.full((height,width,3), 255...)` to `0`.
2. Implement a transparency factor where the pixel color is a mix of the old and new color.
   - **Hint:** If $D < Z$, set `color = 0.5 * new + 0.5 * old`. (Note: This is actually very complex for Z-buffers and usually requires sorting!).

---

## 7. Common Mistakes & Pitfalls
1. **Incorrect Indexing:** Using `z_buffer[x, y]` instead of `[y, x]` (NumPy arrays use `[row, col]`).
2. **Buffer Initialization:** Forgetting to initialize the Z-buffer to Infinity (using 0 instead will mean no objects are ever drawn).
3. **Data Types:** Using `uint8` for the Z-buffer, which can only store values up to 255 and lacks precision.
4. **Coordinate Bounds:** Trying to draw a shape at $X=150$ in a $100$-wide buffer will cause an "Index Out of Bounds" error.

---

## 8. Quick Revision Summary
- Z-buffer = **Depth Per Pixel**.
- Two arrays: one for **Color**, one for **Depth**.
- If New Depth < Buffer Depth $\rightarrow$ **Update Both**.
- This is **Order Independent** (sorting not needed).
- This is the foundation of hardware-accelerated 3D graphics.
- Infinite depth initialization is mandatory.
