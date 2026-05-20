s = "9" * 65
print(s)

while (s.find("999") > -1) or (s.find("222") > -1):
    if s.find("222") > -1:
        s = s.replace("222", "9", 1)
    else:
        s = s.replace("999", "2", 1)
    print(s)
print(s)