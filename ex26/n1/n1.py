#27880
from itertools import combinations
f = open("27880.txt", "r")

temp = f.readline()
temp = temp.split()
free_space = int(temp[0])
count_users = int(temp[1])

users = list()
for line_ in f:
    users.append(int(line_))

f.close()

users_test = [32, 46, 13, 24]

for k in range(count_users, 0, -1):
    perm = combinations(users, k)
    sum_perm = list()
    for i in perm:
        sum_perm.append(sum(i))

    mx = 0
    for j in sum_perm:
        if j < free_space and j > mx:
            mx = j

    if mx > 0:
        print(k)
        break

print('finish')
