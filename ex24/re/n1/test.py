a = open('69932.txt').readline()
nedopustim_posled = [('--','- -'), ('**','* *'),('-0', '- '), ('*0','* '), ('0-',' -'), ('0*',' *'), ('-*','- *'), ('*-','* -')]
for simbol in nedopustim_posled:
    while simbol[0] in a:
        a = a.replace(simbol[0], simbol[1])
a = a.split()
maxi = -1
s = ''
for i in a:
    if len(i) > 0 and i[-1] in '* ':
        i = i[:-1]
    if len(i) > 0 and i[0] in '*':
        i = i[1:]
    if len(i) > 0 and i[-1] in '-':
        i = i[:-1]
    if len(i) > 0 and i[0] in '-':
        i = i[1:]
    while len(i) > 0 and i[0] =='0':
        i = i[1:]
    if '*' in i or '-' in i:
        if maxi < len(i):
            maxi = max(maxi,len(i))
            s = i
print(maxi)
print(s)