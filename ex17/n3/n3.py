#37336
f = open("17.txt", "r")
s1 = f.readline()
res = 0
res_list = list()
while True:
    s2 = f.readline()
    if s2 == "" or s1 == "\n":
        break
    if int(s1) % 3 == 0 or int(s2) % 3 == 0:
        res += 1
        res_list.append(int(s1) + int(s2))
    s1 = s2
print(res, max(res_list))