#45259
l = list()
for i in range(10):
    for j in range(10):
        n = '12345' + str(i) + '7' + str(j) +'8'
        if int(n) % 23 == 0:
            l.append(int(n))
print(sorted(l))