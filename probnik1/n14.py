def sis(num, s):
    res = ""
    while True:
        if num > s:
            res = res + str(num % s)
            num = num // s
        else:
            return(int((res + str(num))[::-1]))

n = (343**6) - (7**10) + 47
print((str(sis(n, 7))).count("6"))
