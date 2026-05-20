#69932
from re import finditer
f = open("test.txt", "r")
s = f.readline()
l = list()

n = r"[678][0678]*[678]|[678]"
p = f"{n}([-*]{n})+"
for i in finditer(p, s):
    print(i.group())
    l.append(len(i.group()))
print(max(l))