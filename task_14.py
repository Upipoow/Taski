fday = int(input())
kday = int(input())
ms = [0] * 7
i = 1
while True:
    ms[fday - 1] = i
    i = i + 1
    fday += 1
    if fday > 7:
        for r in range(len(ms)):
            ms[r] = str(ms[r])
            if ms[r] == "0":
                ms[r] = "  "
            if len(ms[r]) < 2:
                ms[r] += " "
        print(" ".join(ms))
        fday = 1
        m = [0] * 7
    if i > kday:
        for r in range(len(ms)):
            ms[r] = str(ms[r])
            if ms[r] == "0":
                ms[r] = "   "
            if len(ms[r]) < 2:
                ms[r] += " "
        print(" ".join(ms))
        break

