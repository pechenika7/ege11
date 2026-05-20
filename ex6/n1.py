#47210
from turtle import *
k = 20
res = 0
right(90)
tracer(0)

pendown()
begin_fill()
for i in range(3):
    forward(10 * k)
    right(120)
end_fill()
penup()

canvas = getcanvas()
for x in range(-15, 15):
    for y in range(-15, 15):
        if (canvas.find_overlapping(x*k, y*k, x*k, y*k)) == (5,):
            res += 1

print(res)
done()
