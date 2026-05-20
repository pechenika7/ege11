#35998
import string
def g(s):
    res_s = set()
    for ch in alph:
        i1 = s.find(ch)
        i2 = s.rfind(ch)
        if i1 == -1 or i2 == -1:
            continue
        res_s.add(i2 - i1)
    return (max(res_s))


f = open("inf_26_04_21_24.txt", "r")
alph = string.ascii_uppercase
s = ""
set_ = set()
list_ = list()
while True:
    s = f.readline()
    if s == "" or s == "/n":
        break
    if s.count("A") < 25:
        list_.append(s)


for i in list_:
    set_.add(g(i))
print(max(set_))

f.close()