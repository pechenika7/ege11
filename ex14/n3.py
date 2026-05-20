#58481
list_ = ["0", "1", '2', '3', '4', '5', '6', '7', '8', '9', 'a', 'b', 'c', 'd', 'e', 'f']
m = "xy2"
n = "yx"

for p in range(5, 16):
    for x in list_[:p]:
        for y in list_[:p]:
            temp = m.replace("x", x)
            temp = temp.replace("y", y)
            if int('12', p) * int('34', p) == (int(temp, p)):
                temp1 = n.replace("x", x)
                temp1 = temp1.replace("y", y)
                print(int(temp1, p))
                break