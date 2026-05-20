#33196
f = open('24.txt', 'r')
s = f.readline()
ch = set()
res = 0

table = dict()
for i in range(len(s) - 1):
    if s[i] == "A":
        try:
            table[s[i+1]] += 1
        except:
            table[s[i+1]] = 1
            ch.add(s[i+1])

m = table['A']
for i in ch:
    if table[i] > m:
        res = i
        m = table[i]

print(res)