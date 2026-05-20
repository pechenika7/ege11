def f(n):
    res = ""
    while True:
        if n > 5:
            res = res + str(n % 5)
            n = n // 5
        else:
            return(int((res + str(n))[::-1]))

s = f(3*(125**6) + 3 * (25 ** 9) +  (5 **12) - 625)
print("ответ", s)
print("проверка", int(s))
print(3*(125**6) + (3 * (25 ** 9)) + (5 **12) - 625)