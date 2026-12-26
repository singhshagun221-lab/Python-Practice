num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
operation=input("Enter operation (+,-,*,/,%):")
if operation=='+':
    print("The sum of num1 and num2 is ",num1+num2)
elif operation=='-':
    print("The difference of num1 and num2 is ",num1-num2)
elif operation=='*':
    print("The multiplication of num1 and num2 is ",num1*num2)
elif operation=='/':
    print("The division of num1 and num2 is ",num1/num2)
elif operation=='%':
    print("The modulus of num1 and num2 is ",num1%num2)
else:
    print("Invalid Operation")
    