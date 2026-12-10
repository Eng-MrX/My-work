import random
random_number=random.randint(1,10)
guess=""
guess_count=0
guess_limit=3
out=False
while guess!=random_number and not out:
    if guess_count<guess_limit:
        guess=int(input("Guess a number between 1 and 10: "))
        guess_count+=1
    else:
        out=True
if out:
    print("You lose it's",random_number)
else:
    print("That's right you win\nit's",random_number)