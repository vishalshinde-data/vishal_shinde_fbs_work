#Floyd's Triangle.
num = int(input("enter the number"))
for i in range(1, 6):
    for j in range(i):
        print(num, end = ' ')
        num = num+1
    print()    


