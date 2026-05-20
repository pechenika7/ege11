#59713
from itertools import *

k = 0
s = 'ПЯТНИЦА'
x = product(s, repeat=5)

for i in x:
    if (i[0] != 'Н') and (i.count('Я') == 1):
        k += 1
        print(i)
print(k)