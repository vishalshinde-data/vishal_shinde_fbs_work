from userdefine import MyException
try:
    no1=int(input("enter the number1:"))
    no2=int(input("enter the number2:"))

    if no2>0:
        print(no1//no2)
    else:
        raise MYException("Tune second no zero enter kiya hai")   
except MYException as m:
    print(m)

except Exception as e:
    print(e)

