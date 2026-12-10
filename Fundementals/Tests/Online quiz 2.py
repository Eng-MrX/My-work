# #Part 1
# #Basic Counting with for Loops Write a for loop to print the numbers from 1 to 10.
# #Task 1
# for i in range(11):
#     print(i)
# #Counting Backwards Write a for loop to print the numbers from 10 to 1.
# #Task 2
# for r in range(10,0,-1):
#     print(r)
# #Multiples of a Number Write a for loop that prints the multiples of 3 from 3 to 30
# #Task 3
# num=int(input("Enter a number: "))
# print("The multiplication of",num)
# for multiplication in range (1,11):
#     print(multiplication,"*",num,"=",multiplication*num,sep="")
# #part2
# #Repeating until a Condition is Met Use a while loop to print numbers starting from 1,
# # and stop when you reach 5
# #Task 4
number = 1
while number <= 5:
    print(number)
    number += 1
# #Guessing Game Write a while loop that keeps asking the user to guess a number
# #between 1 and 10 until they guess the number 7.
# #Task 5
guess=7
while True:
    number=int(input("Guess a number: "))
    if number==7:
        print("You guessed the number")
        break
    elif number!=7:
        print("You guessed wrong try again")
#Sum of Numbers Write a loop (either for or while)
# that finds the sum of numbers from 1 to 20 and prints the result
#Task 6
sum=0
number=1
for i in range (20):
    sum+=number+i
    print(sum)
# #Counting Letters in a Word Ask the user to enter a word.
# # Use a for loop to count how many letters are in the word, and then print the count
# #Task 7
word=input("Enter a word: ")
for char in range(1,len(word)+1):
    print(char)
# #Create Your Own Think of something you'd like to repeat in a loop.
# # Write your own for or while loop to do it! Explain what your loop does in a comment.
# #Task 8
for i in range (11):
    if i %2==0:
        print(i,"is even")
    else:
        print(i,"is odd")