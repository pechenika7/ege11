for A in range(64):
    B = False
    for x in range(64):
        if ((x&28 !=0) or (x&45 != 0) <= (x&17 == 0) <= (x&A != 0)) == 1:
            B = True
    if B:
        print(A)
        break