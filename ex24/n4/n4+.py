#27691
f = open('zadanie24_1.txt', 'r')
item = f.readline()
res = 0
temp = 0

for ch in item:
    if ch != "A":
        if temp > res:
            res = temp
        temp = 0
    else:
        temp += 1

print(max(temp, res))

f.close()