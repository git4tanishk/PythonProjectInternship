questions = ("capital of india?  ",
             "which planet is the hottest?  ",
             "which animal lays the largest egg?  ")
options=(("A. Delhi","B. Mumbai","C. Chennai","D. Kolkata"),
         ("A. Mercury","B. Venus","C. Earth","D. Jupiter"),
         ("A. ostrich","B. hen","C. fish","D. crow"))
answers=("A","B","A")

score=0
guesses=[]
question_num=0

for question in questions:
    print('-'*7)
    print(questions[question_num])
    for option in options[question_num]:
        print(option)
    guess=input("Enter (A, B, C, D)").upper()
    guesses.append(guess)
    if guess==answers[question_num]:
        print("CORRECT ANSWER!! BRAVO")
        score+=1
    else :print(f"INCORRECT ANSWER!!\nCorrect answer of {question} is {answers[question_num]}")
    question_num+=1
