import time

#Most Efficient
def fun1(n):
    return n*(n+1)/2

# Middle-Ground
def fun2(n):
    s = 0
    for i in range(1, n+1):
        s += i
    return s

# Least Efficient
def fun3(n):
    s = 0
    for i in range(1, n+1):
        for j in range(1, i+1):
            s += 1
    return s

n = 1000
fun1(n)
fun2(n)
fun3(n)