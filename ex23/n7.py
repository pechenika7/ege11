#58225

def f(p0, pn, x):
    res = 0
    if p0 - 2 == pn:
        res += 1
    elif not(p0 - 2 <= pn) and p0 - 2 != x:
        res += f(p0 - 2, pn, x)

    if p0 // 2 == pn:
        res += 1
    elif not(p0 // 2 <= pn) and p0 // 2 != x:
        res += f(p0 // 2, pn, x)

    return(res)

print(f(80, 40, 20)*f(40, 1, 20))