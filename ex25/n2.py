#56525
l = list()
for i in range(10):
    for j in range(1000):
        n = int('1' + str(i) + '7246' + str(j) + '1')
        if n % 4173 == 0:
            l.append(n)
print(sorted(l))