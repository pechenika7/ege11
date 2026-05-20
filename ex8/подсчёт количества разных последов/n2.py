#58237
from itertools import *

s = '0123'
x = product(s, repeat=3)
k = 0

for i in x:
    if (int(i[0]) + int(i[2]) > int(i[1])) and (i[0] != '0'):
        print(i)
        k += 1
print(k)