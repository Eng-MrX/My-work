question_list=[("Are you good at programming?",["yes","no","IDK"],1),
            ("What is the capital of France?", ["Berlin", "Paris", "Madrid"], 2),
            ("Which planet is known as the Red Planet?", ["Mars", "Venus", "Jupiter"], 1),
            ("What is the largest mammal?", ["Elephant", "Blue Whale", "Giraffe"], 2),
            ("What is the currency of Japan?", ["Yuan", "Yen", "Won"], 2),
            ("Who wrote 'Romeo and Juliet'?", ["William Shakespeare", "Jane Austen", "Charles Dickens"], 1),
            ("In which year did World War II end?", ["1943", "1945", "1950"], 2),
            ("What is the capital of Australia?", ["Sydney", "Melbourne", "Canberra"], 3),
            ("Who painted the Mona Lisa?", ["Vincent van Gogh", "Leonardo da Vinci", "Pablo Picasso"], 2),
            ("What is the largest ocean on Earth?", ["Atlantic Ocean", "Indian Ocean", "Pacific Ocean"], 3),
            ("What is the chemical symbol for gold?", ["Au", "Ag", "Fe"],1)
]
# function to welcome user
def greet_user():
    username=input("Enter your name: ")
    print("Hello There",username)
    print("We are happy to test you in our exam")
    print("We will begin now") 
# function that display questions 
def display_Question(Questions):
    print(Questions)
# function that display answers
def display_answers(answer):
    count=0
    for i in answer:
        count+=1
        print(count,".",i,sep="")
# function say that the answer is correct 
def correct_answer():
    print("Correct")
# function say that your answer is wrong and display the correct one
def wrong_answer(Correct_one):
    print("Wrong ,The correct one is",Correct_one)
score=0
greet_user()
for i in question_list:
    display_Question(Questions=i[0])
    display_answers(answer=i[1])
    x=int(input("Enter your answer: "))
    if x==i[2]:
        correct_answer()
        score+=1
    else:
        wrong_answer(Correct_one=i[2])
print("Well done you got",score,"out of 11")