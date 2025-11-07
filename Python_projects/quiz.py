questions = ("Who found radio?: ",
            "What is biggest planet?: ",
             "What is world most populous country?: ",
             "Who found electric bulb?",
             "How many countries in world?")

options =(('A.Marconi','B.Edison','C.Franklin', 'D.Rutherford'),
        ('A.mars','B.earth','C.Jupiter', 'D.neptune'),
        ('A.china','B.indonesia','C.india', 'D.usa'),
        ('A.marconi','B.rutherford','C.bell', 'D.edison'),
        ('A.200','B.194','C.198', 'D.186'))

answers=('A','C','C','D','B')
guesses=[]
score=0
question_num=0


for question in questions:
   print("---------------------------------")
   print(question)
   for option in options[question_num]:
        print(option)

   guess = input("Enter (A,B,C,D): ").upper()
   guesses.append(guess)
   if guess==answers[question_num]:
       print("correct")
  
       score+=1
   else:
       print('incorrect')
       print(f'{answers[question_num]} is the correct answer')
   question_num+=1

print("-------------------------")
print("         RESULTS         ")
print("--------------------------")

print("answers: ",end="")
for answer in answers:
    print(answer,end=" ")
print()

print("guesses: ",end="")
for guess in guesses:
    print(guess,end=" ")
print()

score=int(score/len(questions)*100)
print(f"your score is: {score}%")