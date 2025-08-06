import random
import string

symbols = '!@#$%^&*+-=?'
def default():
    all_Chars=string.ascii_uppercase+string.ascii_lowercase+string.digits+symbols
    password=random.sample(all_Chars,12)
    password=''.join(password)
    print(f"Password Generated => {password}")

def custmoize():
    print("**CUSTOM PASSWORD**")
    length=int(input("Length : "))
    uppercase=(input("Uppercase(y/n): "))
    number=(input("Nubers(y/n): "))
    symbols=(input("Symbols(y/n): "))
    characters=""
    if uppercase=='y':
        characters+=string.ascii_uppercase
    if number=='y':
        characters+=string.digits
    if symbols=='y':
        characters+=symbols
    if not characters:  
        print("Error: Select at least one character type!")
    else:
        # password = ''.join(random.sample(characters, min(length, len(characters))))
        password=random.sample(characters,length)
        password=''.join(password)
        print(f"Password Generated ==> {password}")

def memorable():
    pass

def pin():
    print("**PIN Code**")
    length=int(input("lenght : "))
    ch=string.digits
    passsword=random.sample(ch,length)
    passsword=''.join(passsword)
    print(f"Generated Password ==> {passsword}")

if __name__=='__main__':
    print(" __________________")
    print("|                  |")
    print("|PASSWORD GENERATOR| ")
    print("+__________________+")
    
    is_running=True
    while is_running:
        print("1.Quick Random Password (Default)")
        print("2.Customize Password Settings")
        print("3.Generate Memorable Password")
        print("4.Generate PIN Code")
        print("5.Exit")
        
        choice=int(input("Enter your choice (1-5): "))

        if choice==1:
            default()
        elif choice==2:
            custmoize()
        elif choice==3:
            memorable()
        elif choice==4:
            pin()
        elif choice==5 :
            is_running=False
        else :
            choice=int(input("Enter your choice (1-5): "))