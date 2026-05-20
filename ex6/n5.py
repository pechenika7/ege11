#47309
from turtle import *
k = 20
res = 0
#tracer(0)

begin_fill()
pendown()
for i in range(2):
    forward(8*k)
    right(150)
    forward(8*k)
    right(30)
penup()
end_fill()

canvas = getcanvas()
for x in range(-300, 300):
    for y in range(-300, 300):
        if canvas.find_overlapping(x*k, y*k, x*k, y*k) == (5, ):
            res += 1

print(res)