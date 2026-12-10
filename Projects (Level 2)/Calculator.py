while True:
    while True:
        try:
            num1=float(input("Enter the first number: "))
            break
        except:
            ValueError
            print("Enter a valid answer")
    operator=input("Enter the operator: ")
    while True:
        try:
            num2=float(input("Enter the first number: "))
            break
        except:
            ValueError
            print("Enter a valid answer")
    if operator=="+":
        print(num1,"+",num2,"=",num1+num2,sep="")
    elif operator=="-":
        print(num1,"-",num2,"=",num1-num2)

    elif operator=="*":
        print(num1,"*",num2,"=",num1*num2,sep="")
    elif operator=="/":
        print(num1,"/",num2,"=",num1/num2)
    final=input("Do you want another one?: ").lower()
    if final=="y" or final=="yes":
        break