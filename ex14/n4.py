#69923
def f(n, base = 3):
    res = ''
    while True:
        if n < base:
            res = str(n) + res
            return int(res)
        res = str(n % base) + res
        n = n // base

for x in range(2030):
    if (str(f(3**100)-f(x))).count("0") == 2:
        print(x)
