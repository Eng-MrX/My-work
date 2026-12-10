#Question 1
# Example output:
# My favorite animal is a cat!
animal=input("Enter your favourite animal: ")
print(f"Your favourite animal is {animal}")
#Question 2
# Example input:
# What is your name? Max
# Example output:
# Hello, Max!
user=input("What is your name: ")
print("Hello",user,end="!",sep=",")
#Question 3
# Expected output:
# 1
# 2
# 3
# ...
# 10
for i in range(11):
    print(i)
#Question 4
# Example input:
# temperature = 30
# Example output:
# It's hot outside!
temperature=int(input("Enter the temperature: "))
if temperature>=30:
    print("It's hot outside")
elif temperature<30:
    print("it's cold outside")
#Question 5
# Example input:
# Enter first number: 5
# Enter second number: 7
# Example output:
# The answer is 12
num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
print(num1,"+",num2,"=",num1+num2,sep="")