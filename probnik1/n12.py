def find(sample, surs):
    return sample in surs

str_ = "3" * 68

while find("999", str_) or find("333", str_):
    if find("333", str_):
        str_ = str_.replace("333", "9", 1)
        print(str_)
    else:
        str_ = str_.replace("999", "3", 1)
        print(str_)
print(str_)
