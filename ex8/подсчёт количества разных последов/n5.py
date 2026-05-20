#59741
from itertools import *

k = 0
s = "0234567"
x = permutations(s, 5)

for i in x:
    if (i[0] != '0') and (int(i[0]) % 2 != int(i[1]) % 2) and (int(i[1]) % 2 != int(i[2]) % 2) and (int(i[2]) % 2 != int(i[3]) % 2) and (int(i[3]) % 2 != int(i[4]) % 2):
        k += 1
print(k)