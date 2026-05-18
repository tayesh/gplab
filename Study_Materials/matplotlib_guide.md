# Matplotlib Guide

This guide summarizes the Matplotlib functions and methods used in this project.

## Basic Usage

### Import
```python
import matplotlib.pyplot as plt
```

### Figure and Plotting
- **`plt.figure(figsize=(width, height))`**: Creates a new figure with a specified size.
- **`plt.plot(x, y, color="...")`**: Plots lines or markers.
- **`plt.scatter(x, y, color="...")`**: Creates a scatter plot of points.
- **`plt.text(x, y, "label", ...)`**: Adds text at a specific coordinate.
- **`plt.show()`**: Displays all open figures.

### Customization
- **`plt.title("Title")`**: Sets the title of the plot.
- **`plt.grid()`**: Enables the grid.
- **`plt.axis("equal")`**: Sets the aspect ratio of the axes to be equal.
- **`plt.tight_layout()`**: Adjusts the padding between subplots.

## Subplots and 3D Plotting

### Creating Subplots
- **`fig.add_subplot(rows, cols, index, projection=None)`**: Adds an axes to the figure as part of a subplot arrangement. Use `projection="3d"` for 3D plots.

### 3D Axes Methods (`ax`)
When using a 3D projection:
- **`ax.set_xlim(min, max)`**, **`ax.set_ylim(min, max)`**, **`ax.set_zlim(min, max)`**: Sets the limits for the X, Y, and Z axes.
- **`ax.set_xlabel("label")`**, **`ax.set_ylabel("label")`**, **`ax.set_zlabel("label")`**: Sets labels for the axes.
- **`ax.plot(xs, ys, zs)`**: Plots lines in 3D space.
- **`ax.quiver(x, y, z, u, v, w)`**: Plots a 3D field of arrows (vectors).
- **`ax.text(x, y, z, "label")`**: Adds text in 3D space.
- **`ax.set_title("Title")`**: Sets the title for the specific axes.

## Examples Found in Workspace

### 2D Translation Example
```python
plt.scatter(x, y, color="red")
plt.text(x, y, f"p({x},{y})")
plt.scatter(xnew, ynew, color="blue")
plt.plot([x, xnew], [y, ynew])
plt.title("2D translation")
plt.grid()
plt.show()
```

### 3D Vector Example
```python
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(1, 1, 1, projection="3d")
ax.quiver(0, 0, 0, vector[0], vector[1], vector[2], color='red')
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_zlim(-10, 10)
plt.show()
```
