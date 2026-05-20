from itertools import *

k = 0
s = 'АОУ'
x = product(s, repeat=5)

for i in x:
    k += 1
    print(k, i)
    if i == "УАУАУ":
        print(k)