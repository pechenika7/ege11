#47403
from turtle import *
k = 20
tracer(0)
left(90)

pendown()
# begin_fill()
for i in range(4):
    forward(12*k)
    right(90)
right(30)
for j in range(3):
    forward(8*k)
    right(60)
    forward(8*k)
    right(120)
# end_fill()
penup()

# res = 0
# canvas = getcanvas()
# for x in range(-200, 200):
#     for y in range(-200, 200):
#         print(canvas.find_overlapping(x * k, y * k, x * k, y * k))
#         if canvas.find_overlapping(x*k, y*k, x*k, y*k) == (5,):
#             res += 1
# print(res)
# done()

for x in range(30, -30, - 1):  # Алгоритм построения точек
    for y in range(30, -30, - 1):
        goto(x * k, y * k)
        dot(4)  # точки размером 4 пиксел
done()