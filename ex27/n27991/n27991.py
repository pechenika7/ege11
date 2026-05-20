f = open("27991_A.txt", "r")
r = int(f.readline())
list_ = list()
mx17 = 0

for i in range(r):
    s = (int(f.readline()))
    list_.append(s)
    if s % 17 == 0 and s > mx17:
        mx17 = s


if mx17 == 0:
    print("0 0")
else:
    list_.remove(mx17)
    list_.sort(reverse=True)
    flag = True
    for i in list_:
        if (mx17 - i) % 2 == 0:
            print(mx17, i)
            flag = False
            break
    if flag:
        print("0 0")