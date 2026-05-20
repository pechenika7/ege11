#58237
from itertools import *

s = '0123456'
k = 0
x = product(s, repeat=4)

for i in x:
    if (int(i[0]) > int(i[1]) > int(i[2]) > int(i[3])):
        k += 1
print(k)