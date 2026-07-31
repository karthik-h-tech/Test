def huge():
    total = 0

    for i in range(100):
        if i % 2 == 0:
            total += i
        else:
            total -= i

    for i in range(100):
        if i % 3 == 0:
            total += i

    for i in range(100):
        if i % 5 == 0:
            total += i

    for i in range(100):
        if i % 7 == 0:
            total += i
        else:
            total -= i

    for i in range(100):
        if i % 11 == 0:
            total += i

    return total

huge()
