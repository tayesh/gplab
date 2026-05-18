# NumPy Guide

This guide summarizes the NumPy functions and methods used in this project, primarily for coordinate transformations and vector operations.

## Basic Usage

### Import
```python
import numpy as np
```

### Array Creation and Manipulation
- **`np.array([...])`**: Creates an array (used for vectors and transformation matrices).
- **`np.ones((rows, cols))`**: Creates an array of ones (often used to add a homogeneous coordinate).
- **`np.hstack((arr1, arr2))`**: Stacks arrays horizontally (used to append columns).
- **`array.shape`**: Attribute that returns the dimensions of the array.
- **`array.T`**: Property that returns the transpose of the array.

## Mathematical Functions

### Trigonometry
- **`np.radians(degrees)`**: Converts degrees to radians.
- **`np.degrees(radians)`**: Converts radians to degrees.
- **`np.cos(rad)`**: Computes the cosine of an angle in radians.
- **`np.sin(rad)`**: Computes the sine of an angle in radians.
- **`np.arccos(val)`**: Computes the inverse cosine (returns radians).

### Linear Algebra
- **`np.dot(matrix1, matrix2)`**: Computes the dot product (used for matrix multiplication).
- **`np.linalg.norm(vector)`**: Computes the Euclidean norm (magnitude) of a vector.

## Examples Found in Workspace

### 2D Homogeneous Translation Matrix
```python
translate = np.array([
    [1, 0, tx],
    [0, 1, ty],
    [0, 0, 1]
])
```

### 3D Homogeneous Rotation (Z-axis)
```python
theta_rad = np.radians(theta)
Rz = np.array([
    [np.cos(theta_rad), -np.sin(theta_rad), 0, 0],
    [np.sin(theta_rad),  np.cos(theta_rad), 0, 0],
    [0,                  0,                 1, 0],
    [0,                  0,                 0, 1]
])
```

### Applying Transformation to Multiple Points
```python
# points is a (N, 3) array
ones = np.ones((points.shape[0], 1))
homo_obj = np.hstack((points, ones)) # Result is (N, 4)

# matrix is (4, 4)
# We transpose homo_obj to (4, N) to multiply, then transpose back to (N, 4)
result = np.dot(matrix, homo_obj.T).T
```

### Vector Angle Calculation
```python
# a and b are vectors
dot_product = np.dot(a, b)
magnitudes = np.linalg.norm(a) * np.linalg.norm(b)
angle = np.degrees(np.arccos(dot_product / magnitudes))
```
