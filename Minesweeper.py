import random
import json
from player import Player


class kids:
    def __init__(self,name,geneology,gender,rarity,age=0) -> float:
        self.name=name; self.genes=geneology;self.rarity=rarity; self.age=age; self.gender=gender
        #disfunctinal
    def sellingTheKidsForGamblingDebts(self,cash,sellprice) -> float:
        if self.rarity=="mythic":
            return cash+sellprice*0.5
        elif self.rarity=="legendary":
            return cash+sellprice*0.75
        elif self.rarity=="epic":
            return cash+sellprice*0.85
        elif self.rarity=="rare":
            return cash+sellprice*0,95
        elif self.rarity=="uncommon":
            return cash+sellprice
        else:
            return cash+sellprice*1.2


class Olympus:
    #this is mostly for logging actions and children
    def __init__(self):
        pass
    class Hades:
        #logs your and your childrens death
        def __init__(self):
            self.hadesFileTXT=open("hades.txt","a")
        def deathOfChildOrWife(self,person):
            self.hadesFileTXT+=f"\n{person.name} died"
            Olympus.Hera.removeChild(person)
    class Dionisus:
        #logs gambling and gambling related actions
        def __init__(self):
            self.dionisusFileJson=open("dionisus.txt","a")
    class Hera:
        #defines a hera json for storing family members in the hera.json file (hera is goddess of oa family)
        def __init__(self,player: str):
            self.heraFileJson=open(f"hera{player}.json","a")
            self.heraLoad=json.load(self.heraFileJson)
            self.player=player
        def newChild(self,child):
            newchild={child.name:(child.genes,child.gender,child.rarity)}
            json.dump(newchild,self.heraFileJson,indent=4)
            return {child.name:child.age}

        def callChild(self,childname, childAge):
            #child age is pulled from a dict 
            childinfo=self.heraLoad[childname]
            return kids(childname,childinfo[0],childinfo[1],childinfo[2],childAge)
        def removeChild(self,person):
            if person in self.heraLoad:
                self.heraLoad[person].pop()
            with open(f"hera{self.player}.json","w"):
                json.dump(self.heraLoad,indent=4)


class wifes:
    def __init__(self):
        self.genes={}
        self.pregnant=False
        self.fidelity=random.randint(16-25)
        for i in range(0,25):
            newgen=chr(65+i)
            allel1=random.randint(1,2)
            allel2=random.randint(1,2)
            if allel1 == 1 and allel2==1:
                self.genes[newgen]=newgen
            elif allel1 ==1 and allel2 == 2:
                self.genes[newgen]=newgen.lower()
            elif allel1 == 2 and allel2 == 1:
                self.genes[newgen.lower()]=newgen
            else:
                self.genes[newgen.lower()]=newgen.lower()
    def givingbirth(self,secondSet):
        childrarity=random.randint(1,100)
        if childrarity==1:
            childrarity="legendary"
            if random.randint(1,100)==1:
                childrarity="mythic"
        elif childrarity<6:
            childrarity="epic"
        elif childrarity<21:
            childrarity="rare"
        elif childrarity<46:
            childrarity="uncommon"
        else:
            childrarity="common"
        gender=random.randint(1,11)
        if gender < 5:
            gender = "male"
        elif gender < 10:
            gender = "female"
        else:
            gender = "intersex"
        name = input(f"name your {gender} child \n it is {childrarity} what do you want to name it")
        newgenes={}
        for i in range(0,25):
            randgenWife=random.randint(1-2)
            randgenPlayer=random.randint(1-2)
            if randgenPlayer==1:
                if randgenWife==1:
                    newgenes[self.genes.values()[i]]=secondSet.values()[i]
                if randgenWife==1:
                    newgenes[self.genes.keys()[i]]=secondSet.values()[i]
            if randgenPlayer==2:
                if randgenWife==1:
                    newgenes[self.genes.values()[i]]=secondSet.keys()[i]
                if randgenWife==1:
                    newgenes[self.genes.keys()[i]]=secondSet.keys()[i]
        Olympus.Hera.newChild(kids(name,newgenes,gender,childrarity))
        

def timePassesEverSlowly():
    global pregoLength,pedegry
    for i in pregoLength:
        pregoLength[i] += 1
    for i in pedegry:
        pedegry[i] += 1
        if pedegry[i].values() % 12 == 0:
            print (f"your child {pedegry[i].keys()} turned {pedegry[i].keys()/12} years old today but you missed their birthday because you were sweeping mines.good job, keep going")


def gettingYourWifePregnant():
    global wife,pregnant
    if wife > 0 and pregnant != wife :
        i=0
        while i <= wife - pregnant:
            if random.randint(1,5) == 1:
                pregnant += 1
                pregnant[pregnant] = 1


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
    while not a.isdigit():
        print("Invalid input")
        a = input("enter valid digit: ")
    return int(a)


# def organtrade(organs):
#     cashDollerMoney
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
    global deathCounter, cashDollerMoney, pedegry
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
    if a == "flag" or a == "end" or a == "guess":
        return True
    b = a.split(" ")
    if len(b) == 2:
        if b[0].isdigit() and b[1].isdigit():
            return True
    print("Invalid input")
    return False


babyPrices=20000
amountOfBombsPurchased = 0
items = {}
allitems = {"a":1, "b":2, "c":3,"d":4}
mineNmr = 3 
bigCLICKS = 1
bigClickSize = 2

def main():
    playing = True
    cashDollerMoney = 0
    p1 = Player(cashDollerMoney)
    p2 = Player(cashDollerMoney)

    multiplayer = input("1 or 2 players: ")
    if multiplayer == "1":
        p2.alive = False

    while playing:
        BIGlist = []
        mines = []
        carCounter = 1
        lineCounter = 1
        frame_size = {"S": 3, "M": 5, "L": 10}
        i = 1

        p1.alive = True
        p2.alive = (multiplayer == "2")

#amound of mines and frame
        print("S = 3:3, M = 5:5, L = 10:10")
        frame = input("Set the frame size: S/M/L\n")
        mineNmr = digit_check(input("Ampint of mines"))
        x = frame_size[frame]; y = frame_size[frame]
#        totalSize = x * y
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
    while "0" in BIGlist.count("0") > len(mines) and (p1.alive or p2.alive):
        lineCounter = 0
        while lineCounter <= y:
            print(BIGlist[x * lineCounter: x + (x * lineCounter)])
            lineCounter += 1  
        #print(BIGlist)

        if i % 2 == 1 and p1.alive:
            current_player = p1
            player = "player 1"
        elif p2.alive:
            current_player = p2
            player = "player 2"
        else:
            current_player = p1
            player = "player 1"

        print(f"Its {player} turn")
 
        while True:
            guess = input("Guess a coordinate x y: ")
            if guess == "end" or guess_validation(guess):
                break

        if guess == "end":
            playing = False
            break

#guessing and stuff
        guessX, guessY = guess.split(" ")
        trueGuess = (int(guessX) - 1) + (int(guessY) - 1) * x

        if trueGuess < 0 or trueGuess >= len(BIGlist):
            print("this isnt in the frame")
        else:
            if trueGuess in mines:
                print(f"{player} went boom")
                current_player.alive = False

                if multiplayer == "2" and (p1.alive or p2.alive):
                    w = "player 1" if p1.alive else "player 2"
                    print(f"{w} didnt die and wins")
                    restart = input("You exploded do wish to play again?\n yes/no/shop\n")
                    if restart == "no":
                        playing = False
                        break
            else:
                print("you live")
                BIGlist[trueGuess] = "~"
                i += 1

        if not playing:
            break

    if BIGlist.count(0) == len(mines) or restart == "shop" or (not p1.alive and not p2.alive):
        if not p1.alive and not p2.alive:
            print("everyone died and got send to shop to recover")
       # cashDollerMoney = cashDollerMoney +(mineNmr*5)
        mineNmr += 1
        shop(p1)
        p1.organtrade()
        if multiplayer == "2":
            shop(p2)
            p2.organtrade()

if __name__ == "__main__":
    main()