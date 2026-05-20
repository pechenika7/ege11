#10473
from itertools import *

s = '0123'
x = product(s, repeat=5)
k = 0
for i in x:
    if i.count('1') == 2:
        k += 1
print(k)
