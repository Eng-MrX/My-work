# # Question 1
x=input("Enter something: ")
print(x)
print(type(x))
# # Question 2
user_number=int(input("Enter a number: "))
for i in range(0,user_number+1):
    print(i)
# # Question 3
def even_or_odd(number):
    if number%2==0:
        print(number,"is even")
    else:
        print(number,"Is odd")
even_or_odd(number=int(input("Enter a number to know which is even or odd: ")))
# Question 4
def factorial(number):
    one=1
    total=1
    while one<=number:
            total*=one
            one+=1
    print(total)
factorial(number=int(input("Enter a number to get it's factorial number: ")))
# Question 5
divisible_by_7 =[i for i in range(1, int(input("Enter a number to reach: "))+1) if i % 7 == 0]
print(divisible_by_7)

# Question 6
message=input("Enter a message: ")
count_letters=0
count_digits=0
for char in message:
    if char.isalpha():
        count_letters+=1
    if char.isdigit():
        count_digits+=1
print("Letters count is",count_letters)
print("The digit count is",count_digits)
# Question 7
while True:
    loop=input("Enter anything\nif you type zero you will exit the loop: ")
    if loop=="0":
        print("You have reached the end Bye Bye")
        break
# Question 8
dictionary={"name":"Mazen",
            "age":16,
            "sports":"Gym"}
ordered=input("Enter\n3.Name\n2.Age\n3.Sports\n").lower()
if ordered=="1" or ordered=="name":
    print(dictionary["name"])
elif ordered=="2" or ordered=="age":
    print(dictionary["age"])
elif ordered=="3" or ordered=="sports":
    print(dictionary["sports"])
# Question 9
my_list=[]
while True:
    print("X"*50)
    Q1=input("Hello There\nDo you want\n1.Add something to the basket\n2.delete something from the basket\n3.clear the basket\n4.View basket\n5.exit the programm\n")
    if Q1=="1":
        addon=input("Enter what you need to add to your basket: ")
        my_list.append(addon)
    elif Q1=="2":
        while True:
            deletion=input("Enter what you want to remove: ")
            if deletion not in my_list:
                print("That item is not in the basket")
            else:
                print(deletion,"Is now deleted from your basket")
                break
    elif Q1=="3":
        my_list.clear()
        print("Your basket is now cleared")
    elif Q1=="4":
        print("You basket contains\n",my_list)
    elif Q1=="5":
        print("Thank you for using our programme\nBye Bye")
        break
    else:
        print("Enter a valid answer")