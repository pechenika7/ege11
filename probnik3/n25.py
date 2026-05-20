maxi = 0
for i in range(84052, 84131):
    res = 0
    for j in range(1, i+1):
        if i % j == 0:
            res += 1
        if res > maxi:
            maxi = res
            digit = i
print(maxi, digit)