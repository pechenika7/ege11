#48394
sn15 = "4cx4"
sn13= "x62a"

list_ = ["0", "1", '2', '3', '4', '5', '6', '7', '8', '9', 'a', 'b', 'c']
for x in list_:
    sn15_t = sn15.replace('x', x)
    sn13_t = sn13.replace('x', x)
    if (int(sn15_t, 15) + int(sn13_t, 13)) % 121 == 0:
        print((int(sn15_t, 15) + int(sn13_t, 13)) / 121)
        break