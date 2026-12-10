# 2


def calculator(num1,operator,num2):
    if operator=="+":
        print(num1+num2)
    elif operator=="-":
        print(num1-num2)
    elif operator=="*":
        print(num1*num2)
    elif operator =="/":
        print(num1/num2)

calculator(num1=float(input("Enter the first number: ")),operator=input("Enter the operator: "),num2=float(input("Enter the second number: ")))