# Level 1: Beginner
# Assignment 1: Basic Arithmetic and Variables
# Objective: Introduce variables and basic arithmetic operations.
# Task: Write a program that:
# Prompts the user to input two numbers.
# Calculates and displays the sum, difference, product, and quotient of the two numbers.
#Task 1
num1=float(input("Enter the first number: "))
num2=float(input("Enter the second number: "))
print("The sum of",num1,"+",num2,"=",num1+num2)
print("The diffrence of",num1,"-",num2,"=",num1-num2)
print("The multiply of",num1,"*",num2,"=",num1*num2)
print("The division of",num1,"/",num2,"=",num1/num2)
# Assignment 2: Strings and Input
# Objective: Work with strings and simple user input.
# Task: Create a program that:
# Asks for the user’s first and last name.
# Outputs a greeting with their full name in uppercase.
#Task 2
Full_name=input("Enter you full name: ")
print(Full_name.upper())
# Level 2: Conditionals
# Assignment 1: Basic If-Else
# Objective: Learn if-else logic.
# Task: Write a program that:
# Asks the user for their age.
# Prints “Child” if they are under 12, “Teen” if they are between 13 and 18, and “Adult” if they are over 18.
#Task 3
Age=int(input("Enter your age: "))
if Age<12:
    print("Child")
elif 13<=Age<=18:
    print("Teen")
elif Age>18:
    print("Adult")
# Assignment 2: Temperature Conversion
# Objective: Understand if-else and type casting.
# Task: Create a program that:
# Prompts the user to enter a temperature in Fahrenheit.
# Converts it to Celsius and tells the user if it’s “cold,” “warm,” or “hot” based on the Celsius temperature.
#Task 4

# Level 3: Loops
# Assignment 1: Simple For Loop
# Objective: Practice using for loops.
# Task: Write a program that:
# Prompts the user to enter a number.
# Prints the multiplication table for that number from 1 to 10.
#Task 4
num=int(input("Enter a number: "))
for i in range (11):
    print(num,"*",i,"=",num*i)
# Assignment 2: Sum of Numbers
# Objective: Practice while loops and accumulation.
# Task: Write a program that:
# Continues asking the user for numbers until they enter 0.
# Adds up the numbers and prints the total when they enter 0.
#Task 5
while True:
    Q=input("Enter a message: ")
    if Q=="0":
        break 
# Level 4: Lists and Tuples
# Assignment 1: List of Favorite Foods
# Objective: Work with lists.
# Task: Write a program that:
# Asks the user for their three favorite foods.
# Stores them in a list and prints the list with a friendly message.
#Task 6
favourite_food=[]
i1,i2,i3=input("Enter your three favourite food: ").split()
favourite_food.append(i1)
favourite_food.append(i2)
favourite_food.append(i3)
print(favourite_food)
# Assignment 2: Highest and Lowest Numbers
# Objective: Practice with lists and basic list functions.
# Task: Write a program that:
# Asks the user to enter five numbers, storing them in a list.
# Finds and displays the highest and lowest numbers from the list.
#Task 7 
n1,n2,n3,n4,n5=input("Enter 5 numbers: ").split()
num_list=[]
num_list.append(n1)
num_list.append(n2)
num_list.append(n3)
num_list.append(n4)
num_list.append(n5)
print(num_list)
# Level 5: Dictionaries and Sets
# Assignment 1: Simple Dictionary Lookup
# Objective: Learn to work with dictionaries.
# Task: Create a program that:
# Defines a dictionary with three key-value pairs (e.g., names of friends and their favorite colors).
# Prompts the user to enter a friend’s name and displays their favorite color.
#Task 8
dic={"mazen":"black",
     "khaled":"white",
     "ahmed":"purple"}
print(dic[input("Enter a name").lower()])
# Assignment 2: Unique Words in a Sentence
# Objective: Understand sets and unique elements.
# Task: Write a program that:
# Takes a sentence from the user.
# Splits it into words and displays all unique words in alphabetical order.
#Task 9
word=input("Enter a message: ")
print(sorted(word))
# Level 6: Functions
# Assignment 1: Area Calculations
# Objective: Introduce functions with parameters.
# Task: Write a program that:
# Has two functions: one to calculate the area of a rectangle and one for a circle.
# Prompts the user for inputs to call each function and displays the areas.
#Task 10
def rectangle(length,width):
    Area=length*width
    print("The area of rectangle=",Area)
def circle(radius):
    Area=radius**2*3.14
    print("The area of circle=",Area)
while True:
    Question=input("What do you want to get it's area\n1.Rectangle\n2.circle\n3.Exit\n")
    if Question=="1":
        rectangle(length=float(input("Enter the length of the rectangle: ")),width=float(input("Enter the width of the rectangle: ")))
    elif Question=="2":
        circle(radius=float(input("Enter the radius of the circle: ")))
    elif Question=="3":
        print("Thanks you for using this application")
        break
    else:
        print("Enter a valid option\nTry again")
# Assignment 2: Grading System
# Objective: Apply functions with conditionals.
# Task: Write a function that:
# Takes a score as input and returns a grade (A, B, C, etc.) based on the score.
# Prompt the user for a score, call the function, and display the grade.
def Grade():
    grade=int(input("Enter your grade: "))
    if 0<=grade<=35:
        print("Fail")
    elif 35<grade<75:
        print("Pass")
    elif 75<=grade<=100:
        print("Excellent")

Grade()