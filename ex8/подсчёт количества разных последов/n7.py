#59743
from itertools import *

k = 0
s = 'МАНГУСТ'
x = product(s, repeat=6)

for i in x:
    if (i[0] != 'А') and (i.count('У') >= 1) and (i.count('М') == 2):
        k += 1
print(k)