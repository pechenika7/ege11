def
s = list()
f = open('17.txt', 'r', encoding='utf8')
count_a = 0
count_b = 0
res = 0
for n in range(10000):
    s.append(int(f.readline()))
f.close()