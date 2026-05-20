#33526
f = open('24.txt', 'r')
item = f.readline()

dict_ = dict()

for i in range(len(item)-2):
    if item[i] == item[i+2]:
        try:
            dict_[item[i+1]] += 1
        except:
            dict_[item[i + 1]] = 1

print(dict_)
temp = 0
k = ''
for j in dict_:
    if j.v > temp

print(max(dict_))

f.close()