from fnmatch import *
f = open("24.txt", "r")
s = f.readline()
list_fn = list()
list_ = s.split("A")
for i in list_:
    if fnmatch(i, "*+*"):
        list_fn.append(i)
print(list_fn)
