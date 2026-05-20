#48395
sn18 = "28x2"
sn12 = "93x5"

list_ = ["0", "1", '2', '3', '4', '5', '6', '7', '8', '9', 'a', 'b']
for x in list_:
    sn18_t = sn18.replace('x', x)
    sn12_t = sn12.replace('x', x)
    sum = int(sn18_t, 18) + int(sn12_t, 12)
    if sum % 133 == 0:
        print(sum / 133)
        break