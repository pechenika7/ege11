f = open('inf.txt', 'r')
res = 0
while True:
    s_ = f.readline()
    if s_ == '' or s_ == '\n':
        break
    if s_.count('E') > s_.count('A'):
        res += 1
print(res)
f.close()