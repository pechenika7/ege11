#47248
from turtle import *
right(90)
k = 20
res = 0
tracer(0)

pendown()
begin_fill()
for i in range(4):
    forward(10 * k)
    right(90)

end_fill()
penup()
canvas = getcanvas()
for x in range(-30, 30):
    for y in range(-30, 30):
        if canvas.find_overlapping(x*k, y*k, x*k, y*k) == (5,):
            res += 1

print(res)