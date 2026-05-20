from itertools import *
s = "АИОУЭ"

temp = product(s, repeat = 4)
for i in temp:
    if i == "ИААЭ":
        print(i)