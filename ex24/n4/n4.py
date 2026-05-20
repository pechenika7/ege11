#27691
f = open('zadanie24_1.txt', 'r')
item = f.readline()
res = 0
temp = 0

for i in range(1, len(item)):
    if item[i] == "A" and item[i-1] == "A":
        temp += 1
    else:
        if temp + 1 > res:
            res = temp + 1
        temp = 0
print(res)

f.close()