#7986
from itertools import *

k = 0
s = 'ЗИМА'
x = product(s, repeat=5)

for i in x:
    if (i[0] in ['З', 'М']) and (i[4] in ['И', 'А']):
        k += 1

print(k)