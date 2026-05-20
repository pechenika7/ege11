#47390
from turtle import *
res = 0
k = 50
tracer(0)

left(90)
begin_fill()
pendown()
for i in range(12):
    right(60)
    forward(1 * k)
    right(60)
    forward(1 * k)
    right(270)
penup()
end_fill()

canvas = getcanvas()
for x in range(-100, 100):
    for y in range(-100, 100):
        if canvas.find_overlapping(x*k, y*k, x*k, y*k) == (5, ):
            res += 1

print(res)