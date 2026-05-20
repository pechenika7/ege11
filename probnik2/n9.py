f = open("9.txt", "r")
res = 0
a = 0
b = 0
c = 0
d = 0
temp_list = list()
s = f.readline()
while True:
    if s == "" or s == "\n":
        break
    temp_list = s.split(";")
    a = int(temp_list[0])
    b = int(temp_list[1])
    c = int(temp_list[2])
    d = int(temp_list[3])
    if (a + b < c) or (a + b < d) or (a + c < b) or (a + c < d) or (a + d < b) or (a + d < c) or (b + c < a) or (b + c < d) or (b + d < a) or (b + d < c) or (c + d < a) or (c + d < b):
        res += 1
    s = f.readline()
print(res)
