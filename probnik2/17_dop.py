f = open("17.txt", "r")
list_ = f.readlines()
list_res = list()
for i in list_:
    if len(i) == 4:
        list_res.append(i)
print(sorted(list_res))