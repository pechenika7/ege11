f = open("1_17.txt", "r")
list_ = f.readlines()
list_res = list()
for i in list_:
    if int(i) % 19 == 0:
        list_res.append(i)
print(min(list_res))