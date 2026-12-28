def factorial(n):
    if(n <= 0):
        return 0 
    else:
        return n * factorial(n-1)
n = int(input("enter the number:"))
res = factorial(n)
print(res)    


def fact(n):
    if n == 0:
        return 1
    else:
        return n * fact(n-1)
print(fact(5))    