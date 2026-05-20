f = open("17.txt", "r")
s1 = f.readline()
res = 0
res_list = list()
while True:
    s2 = f.readline()
    if s2 == "" or s2 == "\n":
        break
    if ((len(s1) == 5 and len(s2) != 5) or (len(s1) != 5 and len(s2) == 5)) and (((int(s1)**2) + (int(s2)**2)) % 113 == 0):
        res += 1
        res_list.append(int(s1)**2 + int(s2)**2)
    s1 = s2
print(res, max(res_list))