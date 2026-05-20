s = list()
f = open('17.txt', 'r', encoding='utf8')
for n in range(5000):
    s.append(int(f.readline()))
k = 0
d = 3
ms = -20000

for i in range(len(s)-1):
    if ((s[i] % d == 0) or (s[i+1] % d ==0)):
        k += 1
        if ms < (s[i] + s[i+1]):
            ms = s[i] + s[i+1]
print(k, ms)
f.close()