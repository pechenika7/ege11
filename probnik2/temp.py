f = open('17.txt')
s = [int(i) for i in f]
count = 0
maxi = 0
tritri = 20001
for i in range(len(s)):
    if str(s[i])[-1] =='3':
        if 99 < abs(s[i]) <1000:
            tritri = min (tritri, s[i])
print(tritri)
for i in range(len(s)-1):
    if ((999 < abs(s[i]) <10000) and not(999 < abs(s[i+1]) <10000)) or (not(999 < abs(s[i]) <10000) and (999 < abs(s[i+1]) <10000)):
        if (s[i] ** 2 + s[i+1] ** 2) % tritri == 0:
            count += 1
            maxi = max (maxi, s[i] ** 2 + s[i+1] ** 2)
print(count, maxi)