a = float(input())
b = float(input())
c = float(input())
if a > b:
    m = a
    if m > c:
        print(m)
    else:
        print(c)
else:
    m = b
    if m > c:
        print(m)
    else:
        print(c)