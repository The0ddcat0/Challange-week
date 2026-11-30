import random
from player import Player

def shop(cash):
    global amountOfBombsPurchased, items, shopSize
    print("""
    (`-').-> (`-').->            _  (`-') 
    ( OO)_   (OO )__      .->    \-.(OO ) 
    (_)--\_) ,--. ,'-'(`-')----.  _.'    \ 
    /    _ / |  | |  |( OO).-.  '(_...--'' 
    \_..`--. |  `-'  |( _) | |  ||  |_.' | 
    .-._)   \|  .-.  | \|  |)|  ||  .___.' 
    \       /|  | |  |  '  '-'  '|  |      
    `-----' `--' `--'   `-----' `--'      
        """)
    print(f" you have {cash} silly linguini dollars")
    amountUniqueItems = random.randint(0, shopSize)
    shopStock = {}
    i = 0

    while i < amountUniqueItems:
        tempRandom = random.randint(0, len(items["unicum"]))
        shopStock[i] = items["unicum"](list(items["unicum"])[tempRandom])
        items["unicum"].pop(list [items["unicum"]] [tempRandom])
        i+=1
    while i + amountUniqueItems <= shopSize:
        tempRandom = random.randint(0, len(items["nonunicum"]))
        shopStock[i] = items["nonunicum"][(list(items["nonunicum"].keys()))][tempRandom]
        i += 1
    print(shopStock)

def digit_check(a):
    work = True
    while work:
        if a.isdigit():
            return True
        print("Invalid input")
        return False

# def organtrade():
#     global cashDollerMoney,organs
#     if cashDollerMoney<0:
#         print("uh oh you defaulted")    
#     i=0
#     while i < len(organs) and cashDollerMoney<0:
#         if cashDollerMoney + list(organs.values())[i] >= 0:
#             print(f"the loanshark took {list(organs.keys())[i]}")
#             organs.pop(list(organs.keys())[i])
#             cashDollerMoney = cashDollerMoney + list(organs.values())[i]
#         i+=1

def mortis():
    global deathCounter,cashDollerMoney,pedegry
    if deathCounter <= 0:
        print("you died l bozo")
    if len(pedegry) > 0:
        i = 0
        oldestChild = 0
        oldestChildAge = 0
        while len(pedegry) - 1 >= i:
            if list(pedegry.values())[i] > oldestChildAge:
                oldestChild = list(pedegry.keys())[i]
                oldestChildAge = list(pedegry.values())[i]
        print (f"you are now {oldestChild} you are {oldestChildAge/12} and have all your organs and inhearited {cashDollerMoney} sl$")

def timePassesEverSlowly():
    global pregoLength,pedegry
    for i in pregoLength:
        pregoLength[i] += 1
    for i in pedegry:
        pedegry[i] += 1
        if pedegry[i].values() % 12 == 0:
            print (f"your child {pedegry[i].keys()} turned {pedegry[i].keys()/12} years old today but you missed their birthday because you were sweeping mines.good job, keep going")

def givingbirth():
    global pregoLenght,pedegry
    if 9 in pregoLength.values:
        gender=random.randint(1,11)
        if gender < 5:
            gender = "male"
        elif gender < 10:
            gender = "female"
        else:
            gender = "intersex"
        name = input(f"name your {gender} child")
        pedegry[name] = 0

def gettingYourWifePregnant():
    global wife,pregnant
    if wife > 0 and pregnant != wife :
        i=0
        while i <= wife - pregnant:
            if random.randint(1,5) == 1:
                pregnant += 1
                pregnant[pregnant] = 1

def sellingTheKidsForGamblingDebts():
    global pedegry, cashDollerMoney
    if len(pedegry) > 0:
        sellingTheKids=input("do you wanna sell any kids Y/N")
        if sellingTheKids == "Y":
            for i in pedegry.keys():
                ForGamblingDebts=input(f"do you want to sell {i} Y/N")
                if ForGamblingDebts == "":
                    pedegry.pop(i)
                    cashDollerMoney += babyPrices

def make_mines(mineNmr, x, y):
    mines = []
    i = 0

    while i <= int(mineNmr):
        randMine = (random.randint(1, y) - 1) * x + random.randint(1, x)
        mines.insert(0, randMine)
        i += 1    
    return mines

def guess_validation(a):
    if a == "end" or a == "guess":
        return True
    b = a.split(" ")
    if len(b) == 2:
        if b[0].isdigit() and b[1].isdigit():
            return True
    print("Invalid input")
    return False


babyPrices = 20000
amountOfBombsPurchased = 0
items = {}
allitems = {"a":1, "b":2, "c":3,"d":4}
cashDollerMoney = 0 
bigCLICKS = 1
bigClickSize = 2

def main():
    playing = True

    while playing:
        BIGlist = []
        mines = []
        carCounter = 1
        lineCounter = 1
        frame_size = {"S": 3, "M": 5, "L": 10}

        i = 1

#amound of mines and frame
        if True:
            print("S = 3:3, M = 5:5, L= 10:10")
            frame = input("Set the frame size: S/M/L\n")
            mineNmr = digit_check(input("Ampint of mines"))
            x = frame_size[frame]; y = frame_size[frame]
#           totalSize = x * y
            mines = make_mines(mineNmr, x, y)
            print("To end game type: end")
        
#creates field        
            while lineCounter <= y:
                if carCounter >= x:
                    carCounter = 0
                    lineCounter = lineCounter + 1
                BIGlist.append("0")
                carCounter = carCounter + 1
                #print(carCounter)
        while "0" in BIGlist:
            lineCounter = 0
            while lineCounter <= y:
                print(BIGlist[x * lineCounter: x + (x * lineCounter)])
                lineCounter += 1  
            #print(BIGlist)
            
            while True:
                guess = input("Guess a coordinate x y: ")
                if guess_validation(guess):
                    break

#guessing and stuff
            guessX, guessY = guess.split(" ")
            trueGuess = (int(guessX) - 1) + (int(guessY) - 1) * x

            if trueGuess < 0 or trueGuess >= len(BIGlist):
                print("this isnt in the frame")
            else:
                if trueGuess in mines:
                    restart = input("You exploded do wish to play again?\n yes/no/shop\n")
                    if restart == "no":
                        playing = False
                        break

                else:
                    print("you live")
                    BIGlist[trueGuess] = "~"

            if guess == "end":
                playing = False
                break

    if "0" not in BIGlist or restart == "shop":
       # cashDollerMoney = cashDollerMoney +(mineNmr*5)
        mineNmr += 1
        shop()
        organtrade()

if __name__ == "__main__":
    main()