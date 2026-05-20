f = open("18.txt", "r")
list_ = list()
temp_ = f.readlines()
for i in temp_:
    list_.append(float(i))
s_res = 0
s = 0
for i in range(len(list_)-1):
    if list_[i] > list_[i+1]:
        s += list_[i]
    else:
        if s_res < s:
            s_res = s
        s = 0
print(s_res)