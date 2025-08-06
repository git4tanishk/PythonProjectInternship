import random
xState=[0,0,0,0,0,0,0,0,0]
yState=[0,0,0,0,0,0,0,0,0]
choose=(0,1,2,3,4,5,6,7,8)

def print_board():
    zero= 'x' if xState[0] else ('O' if yState[0] else 0)
    one= 'x' if xState[1] else ('O' if yState[1] else 1)
    two= 'x' if xState[2] else ('O' if yState[2] else 2)
    three= 'x' if xState[3] else ('O' if yState[3] else 3)
    four= 'x' if xState[4] else ('O' if yState[4] else 4)
    five= 'x' if xState[5] else ('O' if yState[5] else 5)
    six= 'x' if xState[6] else ('O' if yState[6] else 6)
    seven= 'x' if xState[7] else ('O' if yState[7] else 7)
    eight= 'x' if xState[8] else ('O' if yState[8] else 8)
    print(f"{zero} | {one} | {two} ")
    print("-----------")
    print(f"{three} | {four} | {five} ")
    print("-----------")
    print(f"{six} | {seven} | {eight} ")

def bot(guesses,xState,yState,bot_value,turn):
    botvalue.append(bot_value)
    print(f"Bot played at position : {bot_value}")
    if(turn==0):
        print("X's chance to play ")
        xState[bot_value]=1
    else:
        print("O's chance to play ")
        yState[bot_value]=1

if __name__ =='__main__':
    guesses=[]
    botvalue=[]
    value1=0
    print("Welcome to Tic Tac Toe Game !!")
    turn=int(input("For X enter 1 and for O enter 0 : "))
    print_board()
    is_running=True
    while is_running:
        if(turn==1):
            print("X's chance to play ")
            value=int(input("please enter a value for position(0-8): "))
            value1=value
            if value1 in guesses or value1 in botvalue:
                print("position already taken!!")
                continue
            if not 0<=value1<=8:
                print("invalid input")
                continue
            xState[value1]=1
            guesses.append(value1)
        elif(turn==0):
            print("O's chance to play ")
            value=int(input("please enter a value for position(0-8): "))
            value1=value
            if value1 in guesses or value1 in botvalue:
                print("position already taken!!")
                continue
            if not 0<=value1<=8:
                print("invalid input")
                continue
            yState[value1]=1
            guesses.append(value1)
        else:
            print("Invalid input")
            turn=int(input("For X enter 1 and for O enter 0 : "))
            continue
        
        remaing=tuple(x for x in choose if x not in guesses and x not in botvalue)
        if remaing:
            bot_value=random.choice(remaing)
            bot(guesses,xState,yState,bot_value,turn)
        print_board()
        turn = 1 - turn  