import sys
import numpy as np
from PyQt5.QtWidgets import QApplication,QWidget,QVBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as Canvas
from matplotlib.figure import Figure

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Vector Addition")


fig = Figure()
canvas = Canvas(fig)
layout = QVBoxLayout()
layout.addWidget(canvas)
window.setLayout(layout)

ax = fig.add_subplot(111)

A = np.array([3,4])
B = np.array([-2,1])
R = A+B
S = A-B

for v,c,name in [(A,"b","A"),(B,"g","B"),(R,"r","R"),(S,"y","S")]:
    ax.quiver(0,0,v[0],v[1],angles="xy",scale_units="xy",scale=1,color=c)
    
    ax.text(v[0]+0.1,v[1]+0.1,f"{name}({int(v[0])},{int(v[1])})",color=c,fontsize=12)
    
ax.set_xlim(-3,6)
ax.set_ylim(-3,6)
ax.axhline(0)
ax.axvline(0)
ax.grid(True)  

canvas.draw()
window.show()
sys.exit(app.exec_())                                                  