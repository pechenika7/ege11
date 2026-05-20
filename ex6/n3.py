#47303
from turtle import *
res = 0
right(90)
k = 20
tracer(0)

begin_fill()
pendown()
for i in range(2):
    forward(5 * k)
    right(90)
    forward(10 * k)
    right(90)
penup()
end_fill()

canvas = getcanvas()
for x in range(-40,40):
    for y in range(-40, 40):
        if canvas.find_overlapping(x*k, y*k, x*k, y*k) != ():
            res += 1
print(res)