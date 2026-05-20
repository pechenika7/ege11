f = open("1_17.txt", "r")
s1 = f.readline()
n = 10089
res = 0
sum_ = 0
while True:
    s2 = f.readline()
    if s2 == "" or s2 == "\n":
        break
    if int(s1) % n == 0 or int(s2) % n == 0:
        res += 1
        if sum_ < int(s1) + int(s2):
            sum_ += int(s1) + int(s2)
    s1 = s2
print(res, sum_)
