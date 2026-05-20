f = open("9.txt", "r")
res = 0
list1 = list()
list2 = list()
while True:
    s = f.readline()
    if s == "" or s == "\n":
        break
    list1 = s.split(';')
    for i in list1:
        list2.append(int(i))
    if list2[0] !=list2[1] and list2[0] !=list2[2] and list2[0] !=list2[3] and list2[0] !=list2[4] and list2[1] != list2[2] and list2[1] !=list2[3] and list2[1] !=list2[4] and list2[2] !=list2[3] and list2[2] !=list2[4] and list2[3] !=list2[4]:
        maxi = max(list2)
        list2.remove(maxi)
        mini = min(list2)
        list2.remove(mini)
        if (3 * (maxi + mini)) <= (2 * (sum(list2))):
            res += 1

print(res)