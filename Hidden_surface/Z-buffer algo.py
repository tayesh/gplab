import numpy as np
import matplotlib.pyplot as plt

width, height = 100, 100
color_buffer = np.full((height,width,3),255,dtype = np.uint8)
z_buffer = np.full((height,width),float('inf'))

shapes = [
    (50, [255, 0, 0], [20, 70, 20, 70]), # লাল
    (20, [0, 0, 255], [40, 90, 40, 90]), # নীল
    (80, [0, 255, 0], [10, 50, 10, 50]), # সবুজ
]

def draw_shapes(shape_list): 
    for shape in shape_list:
        d,c,crd = shape
        x1,x2,y1,y2 = crd
        
        for x in range(x1,x2):
             for y in range(y1,y2):
                if d < z_buffer[y, x]:
                    z_buffer[y,x] = d
                    color_buffer[y,x] = c
draw_shapes(shapes)

plt.figure(figsize=(6, 6))
plt.imshow(color_buffer)
plt.title("Z-Buffer with List of Tuples")
plt.show()