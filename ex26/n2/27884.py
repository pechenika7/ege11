#27884
f = open('27884.py', 'r')
temp = f.readline()
temp = temp.split()
empty_space = int(temp[0])
count_users = int(temp[1])

users = list()
for line_ in f:
    users.append(int(line_))