#16825

def f(p0, pn, x, y):
    res = 0
    if p0 + 1 == pn:
        res += 1
    elif not(p0 + 1 >= pn) and p0 + 1 != x and p0 + 1 != y:
        res += f(p0 + 1, pn, x, y)
    if p0 * 2 == pn:
        res += 1
    elif not(p0 * 2 >= pn) and p0 * 2 != x and p0 * 2 != y:
        res += f(p0 * 2, pn, x, y)
    if p0 + 3 == pn:
        res += 1
    elif not(p0 + 3 >= pn) and p0 + 3 != x and p0 + 3 != y:
        res += f(p0 + 3, pn, x, y)
    return res

print(f(3, 16, 6, 12))