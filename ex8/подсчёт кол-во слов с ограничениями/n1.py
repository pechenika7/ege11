#7667
from itertools import *
k = 0
s = 'ЕГЭ'
x = product(s, repeat=5)

for i in x:
    if (i[0] != 'Г'):
        k += 1
print(k)