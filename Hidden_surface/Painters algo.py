import matplotlib.pyplot as plt
import matplotlib.patches as patch

shapes = [
    (10,'red',[0.4,0.4,0.4,0.4]),
    (20,'green',[0.1,0.1,0.4,0.4]),
    (15,'blue',[0.25,0.25,0.4,0.4]) 
]

def get_depth(shape_touple):
    return shape_touple[0]

shapes.sort(key=get_depth,reverse=True)

fig = plt.figure(figsize=(6,6))
ax = plt.subplot(1,1,1)
ax.set_xlim(0,1)
ax.set_ylim(0,1)
ax.set_facecolor('white')

for depth,color,pos in shapes:
    rect = patch.Rectangle((pos[0],pos[1]),pos[2],pos[3],
                           color=color,ec='white',lw=2,label=f"Depth: {depth}")
    ax.add_patch(rect)
    
plt.legend()
plt.title("Painters Algorithm")
plt.show()