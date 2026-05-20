f = open('24.txt')
s = f.readline()
#s = 'XYXYYZYZYZYZ'

res = 0
temp = 0
i = 1
prev = s[0]
while True:
    if i == len(s):
        if temp > res:
            res = temp
        break
    if s[i] == prev:
        if temp > res:
            res = temp
        temp = 0
    else:
        temp += 1
        prev = s[i]
    i = i+1

print(res)
f.close()