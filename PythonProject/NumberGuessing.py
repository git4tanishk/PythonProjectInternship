import random 

lowest_num=0
highest_num=100
answer=random.randint(lowest_num,highest_num)
guesses=0
score =0
is_running=True

print("Welcome To Number Guesssing Game !!! ")
print('-'*30)
while is_running:

    guess=int(input(f"Enter number b/w {lowest_num} and {highest_num} : "))

    # if guess.isdigit():
    #     pass
    # else:
    #     print("invalid input")
    #     print(f"Please sect a number b/w {lowest_num} and {highest_num} : ")
    
    if guess>answer:
        print("Your Guess is **TOO HIGH!!**")
    elif guess<answer:
        print("Your Guess is **TOO LOW!!**")
    else:
        print("BRAVO!!! you got it right")
        is_running =False
    