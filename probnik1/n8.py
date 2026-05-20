from itertools import permutations

list_ = ["А","Н","П"]
res = list()
for i in range(201):
    res.append(permutations(list_, 5))
print(res[201])