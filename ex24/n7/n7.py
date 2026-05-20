#36037
f = open("24.txt", "r")
s_ = f.readline()
#s_ = "YYYYXZZYXZZYXXXXX"

res = 0
while True:
    pos = s_.find("XZZY")
    if pos == -1:
        if len(s_) > res:
            res = len(s_)
        break
    else:
        if pos > res:
            res = pos
        s_ = s_[pos+4:]

print(res)