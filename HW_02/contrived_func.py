import math


def contrived_func(val):

    a = val + math.sqrt(abs(val*3)) < 20
    b = val ** 5 % 3 != 0
    c = val * 5 + val / 3 > 200
    d = val ** 2 < 2

    print(a)
    print(b)
    print(c)
    print(d)
    print((a or b))
    print((a and b))
    print((b and c))
    print((a and b) or (b and c) and d)
    print((b or c))
    print((a or b) or (b or c))

    if a or b:
        if (a and b) or (b and c) and d:
            pass
        else:
            pass
    else:
        if (a or b) or (b or c):
            pass
        else:
            pass

    if a and b:
        pass
    else:
        pass

    print("------------------------------------")

    # return(a, b, c, d)
    # return((a or b), (a and b), (b and c), ((a and b) or (b and c) and d), b or c, ((a or b) or (b or c)))
    