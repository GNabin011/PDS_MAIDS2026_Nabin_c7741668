<<<<<<< HEAD
def calc(a, b, c=[]):
    x=0
    for i in a:
        if(i>10):
            x=x+i
        else:
            x=x-1
    if b==True:print("Result is:",x)

    return x
data=[1,5,12,20,3]
result=calc(data,True)
print(result)
=======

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
>>>>>>> 14c55265f231d1b7d0dfca3b35686c4790448eec
