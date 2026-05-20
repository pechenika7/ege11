#47307
from turtle import *
right(90)
res = 0
k = 20
#tracer(0)

pendown()
begin_fill()
for i in range(2):
    forward(10 * k)
    right(60)
    forward(10 * k)
    right(120)
penup()
end_fill()

canvas = getcanvas()
for x in range(-300, 300):
    for y in range(-300, 300):
        if canvas.find_overlapping(x*k, y*k, x*k, y*k) == (5,):
            res += 1
print(res)