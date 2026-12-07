
def calc(a, b, c=[]):
    x = 0

    for i in a:
        if i > 10:
            x = x + i
        else:
            x = x - 1

    if b == True:
        print("Result is:", x)

    return x


data = [1, 5, 12, 20, 3]

result = calc(data, True)
print(result)
