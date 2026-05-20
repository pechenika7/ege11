s = list()
f = open('17.txt', 'r', encoding='utf8')
for n in range(10000):
    s.append(int(f.readline()))
k = 0
d = 160
p = 7
ms = 0

for i in range(len(s)):
    for j in range(i+1, len(s)):
        if ((s[i] % d) != (s[j] % d)) and ((s[i] % p == 0) or (s[j] % p ==0)):
            k += 1
            if  ms < (s[i] + s[j]):
                ms = s[i] + s[j]
print(k, ms)
f.close()