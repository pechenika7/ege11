#29674
from math import ceil

f = open("inf_22_10_20_26.txt", "r")
count = f.readline()

list_ = list()
for i in f:
    list_.append(int(i))

list_.sort()

r = 0
for j in list_:
    if j <= 50:
        r += 1
list_min = list_[:r]
sum_min = sum(list_min)
list_ = list_[r:]

sum_sale = 0
list_sale = list_[:len(list_)//2]
for k in list_sale:
    sum_sale += ceil(k * 0.75)
list_ = list_[len(list_)//2:]

sum_ = 0
for l in list_:
    sum_ += l

res = sum_min + sum_sale + sum_
print(res)
print(max(list_sale))
print(min(list_sale))
