print("\n CALCULATOR \n")
num1=float(input("Enter the First Number : "))
num2=float(input("Enter the First Number : "))
operation=input("Enter the operation + ,-,*,**,/,//,% : ")

if operation=='+':
    print("The result obtained",num1+num2)
elif operation=='-':
    print("The result obtained",num1-num2)    
elif operation=='*':
    print("The result obtained",num1*num2)    
elif operation=='**':
    print("The result obtained",num1**num2)    
elif operation=='/':
    print("The result obtained",num1/num2)    
elif operation=='//':
    print("The result obtained",num1//num2)    
elif operation=='%':
    print("The result obtained",num1%num2)    
else:
    print("Enter the valid operation ")


