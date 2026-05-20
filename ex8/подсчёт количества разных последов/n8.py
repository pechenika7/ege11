#59831
from itertools import *

k = 0
t = ['51', '53', '57', '15', '35', '75']
x = product('012345678', repeat=5)

for i in x:
    res = ''.join(i)
    if res[0] != '0' and res.count('5') == 1 and (t[0] not in res):
        k += 1

print(k)