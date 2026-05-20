from itertools import combinations
users = [32, 46, 13, 24]
free_space = 70
count_users = 4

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