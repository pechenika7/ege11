#18503
def f(p0, pn, x):

    res = 0
    if p0 + 1 == pn:
        res += 1
    if not(p0 + 1 >= pn) and p0 + 1 != x:
        res += f(p0 + 1, pn, x)

    if p0 + 2== pn:
        res += 1
    if not(p0 + 2 >= pn) and p0 + 1 != x:
        res += f(p0 + 2, pn, x)

    if p0 * 3  == pn:
        res += 1
    if not(p0 * 3 >= pn) and p0 + 1 != x:
        res += f(p0 * 3, pn, x)
    return res

print(f(1, 10, 13) * f(10, 15, 13))
print(f(1, 10, 13))
print(f(10, 15, 13))