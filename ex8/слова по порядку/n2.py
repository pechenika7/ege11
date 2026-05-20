#7457
from itertools import *

k = 0
s = "КЛРТ"
x = product(s, repeat=4)

for i in x:
    k += 1
    #print((k, i))
    if k == (67):
        print(i)