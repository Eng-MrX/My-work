database=[]
def create_new_account():
    print("Fill out your details please")
    account_number=int(input("Enter your new account number numbers only please: "))
    for i in database:
        if account_number==i["account_number"]:
            print("Sorry this number is registred to someone else")
    data={"account_number":account_number,
          "balance":0}
    database.append(data)
    

def deposite():
    check_in=int(input("Enter your account number: "))
    for i in database:
        if check_in==i["account_number"]:
            print("How much money do you want to deposite")
            add_money=int(input("Enter the amount: "))
            i["balance"]+=add_money
def withdraw():
        check_in=int(input("Enter your account number: "))
        for i in database:
            if check_in==i["account_number"]:
                print("How much money do you want to deposite")
                withdraw_money=int(input("Enter the amount: "))
                i["balance"]-=withdraw_money

def view_balance():
    check_in=int(input("Enter the account number: "))
    for i in database:
        if check_in==i["account_number"]:
            print("you have",i["balance"],"in your account")

while True: 
    print("\n"*4)
    print("Welcome to our bank system\nHow do you want us to help you today\n1.Creat an account\n2.deposite\n3.Withdraw\n4.check balance\n5.Exit")
    Decision=input("Your answer: ")
    if Decision=="1":
        create_new_account()
    elif Decision=="2":
        deposite()
    elif Decision=="3":
        withdraw()
    elif Decision=="4":
        view_balance()
    elif Decision=="5":
        break