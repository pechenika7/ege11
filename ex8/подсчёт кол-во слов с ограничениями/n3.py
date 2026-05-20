#9760
from itertools import *

k = 0
s = 'АВСХ'
x = product(s, repeat=5)

for i in x:
    if i[1] != 'Х' and i[2] != 'Х' and i[3]!= 'Х' and  i[4] != 'Х':
        k+= 1
print(k)