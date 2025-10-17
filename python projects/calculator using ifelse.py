num1=eval(input("Enter the value = "))
opr =input("Enter the operator(+,-,*,/) = ")
num2= eval(input("Enter the num2 = "))

if opr=="+":
    print(num1+num2)
else:
    print("not +")    

if opr=="-":
    print(num1-num2)
else:
    print("not -")
    
if opr=="*":
    print(num1+num2)
else:
    print("not *")    

if opr=="/":
    print(num1+num2)
else:
    print("not /")
    

if opr!="+" and opr!="-" and opr!="*" and opr!="/":
    print("invalid operator")
    
