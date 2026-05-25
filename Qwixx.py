import random
def intialrolls():
    global WD1
    global WD2
    global RD
    global GD
    global BD
    global YD
    WD1 = random.randint(1,6)
    WD2 = random.randint(1,6)
    RD = random.randint(1,6)
    GD = random.randint(1,6)
    BD = random.randint(1,6)
    YD = random.randint(1,6)
def globalValues():
    global LatestRedNumberP1, LatestYellowNumberP1, LatestGreenNumberP1, LatestBlueNumberP1
    global LatestRedNumberP2, LatestYellowNumberP2, LatestGreenNumberP2, LatestBlueNumberP2
    global RedFilledP1, YellowFilledP1, GreenFilledP1, BlueFilledP1
    global RedFilledP2, YellowFilledP2, GreenFilledP2, BlueFilledP2
    global move
    global RedUsed
    global YellowUsed
    global GreenUsed
    global BlueUsed
    global WhiteUsed
    global RedLocked,YellowLocked,GreenLocked,BlueLocked
    global P1rowslocked,P2rowsLocked
    global Player1Lives, Player1Penalties
    global Player2Lives, Player2Penalties
    LatestRedNumberP1 = 1
    LatestYellowNumberP1 = 1
    LatestGreenNumberP1 = 13
    LatestBlueNumberP1 = 13
    LatestRedNumberP2 = 1
    LatestYellowNumberP2 = 1
    LatestGreenNumberP2 = 13
    LatestBlueNumberP2 = 13
    RedFilledP1 = 0
    YellowFilledP1 = 0
    GreenFilledP1 = 0
    BlueFilledP1 = 0
    RedFilledP2 = 0
    YellowFilledP2 = 0
    GreenFilledP2 = 0
    BlueFilledP2 = 0
    move = "[placeholder]"
    RedUsed = False
    YellowUsed = False
    GreenUsed = False
    BlueUsed = False
    WhiteUsed = False
    RedLocked = False
    YellowLocked = False
    GreenLocked = False
    BlueLocked = False
    P1rowslocked = 0
    P2rowsLocked = 0
    Player1Penalties = 0
    Player2Penalties = 0
    Player1Lives = 4
    Player2Lives = 4
    
player1 = 0
player2 = 0

def gameplay():
    global LatestRedNumberP1, LatestYellowNumberP1, LatestGreenNumberP1, LatestBlueNumberP1
    global LatestRedNumberP2, LatestYellowNumberP2, LatestGreenNumberP2, LatestBlueNumberP2
    global RedFilledP1, YellowFilledP1, GreenFilledP1, BlueFilledP1
    global RedFilledP2, YellowFilledP2, GreenFilledP2, BlueFilledP2
    global move
    global RedUsed
    global YellowUsed
    global GreenUsed
    global BlueUsed
    global WhiteUsed
    global RedLocked,YellowLocked,GreenLocked,BlueLocked
    global P1rowslocked,P2rowsLocked
    global Player1Lives, Player1Penalties
    global Player2Lives, Player2Penalties 
    intialrolls()
    
    print("White dice =",WD1,WD2)
    print("Red Dice = ",RD)
    print("Green dice =",GD)
    print("Blue dice =", BD)
    print("Yellow dice =", YD)
    player1action = input("Do you want to use dice player 1")
    printBoard()
    if player1action == "Yes" and Player1Lives != 0:
        while move != "none":
            move = input("What colour do you want to do first: ")
            if move == "White" and WhiteUsed == False:
                numberused = WD1+WD2
                colour = input("What colour would you like to put it on")
                if colour == "Red" and numberused > LatestRedNumberP1 and RedLocked == False:
                    RedFilledP1 += 1
                    LatestRedNumberP1 = numberused
                    if numberused == 12 and RedLocked == False and RedFilledP1 >= 5: 
                        RedLocked = True
                        P1rowslocked += 1
                if colour == "Yellow" and numberused > LatestYellowNumberP1 and YellowLocked == False:
                    YellowFilledP1 +=1
                    LatestYellowNumberP1 = numberused
                    if numberused == 12 and YellowFilledP1 >= 5:
                        YellowLocked = True
                        P1rowslocked += 1
                if colour == "Green" and numberused < LatestGreenNumberP1 and GreenLocked == False:
                    GreenFilledP1 +=1
                    LatestGreenNumberP1 = numberused
                    if numberused == 2 and GreenFilledP1 >= 5:
                        GreenLocked = True
                        P1rowslocked += 1
                if colour == "Blue" and numberused < LatestBlueNumberP1 and BlueLocked == False:
                    BlueFilledP1 += 1
                    LatestBlueNumberP1 = numberused
                    if numberused == 2 and BlueFilledP1 >= 5:
                        BlueLocked = True
                        P1rowslocked += 1
                WhiteUsed = True
                
                
            if move == "Red" and RedLocked == False:
                whichWhite = int(input("which white dice (1 or 2)"))
                if whichWhite == 1:
                    numberused = WD1 + RD
                    if LatestRedNumberP1 < numberused:
                        RedFilledP1 +=1
                        LatestRedNumberP1 = numberused
                    if numberused == 12 and RedLocked == False and RedFilledP1 >= 5: 
                        RedLocked = True
                        P1rowslocked += 1
                if whichWhite == 2:
                    numberused = WD2 + RD
                    if LatestRedNumberP1 < numberused:
                        RedFilledP1 +=1
                        LatestRedNumberP1 = numberused
                    if numberused == 12 and RedLocked == False and RedFilledP1 >= 5: 
                        RedLocked = True
                        P1rowslocked += 1
                        
                RedUsed = True
            if move == "Yellow" and YellowLocked == False:
                whichWhite = int(input("which white dice (1 or 2)"))
                if whichWhite == 1:
                    numberused = WD1 + YD
                    if LatestYellowNumberP1 < numberused:
                        YellowFilledP1 +=1
                        LatestYellowNumberP1 = numberused
                if whichWhite == 2:
                    numberused = WD2 + YD
                    if LatestYellowNumberP1 < numberused:
                        YellowFilledP1 +=1
                        LatestYellowNumberP1 = numberused
                if numberused == 12 and YellowFilledP1 >= 5:
                    YellowLocked = True
                    P1rowslocked += 1
                YellowUsed = True
            
            if move == "Green" and GreenLocked == False:
                whichWhite = int(input("which white dice (1 or 2)"))
                if whichWhite == 1:
                    numberused = WD1 + GD
                    if LatestGreenNumberP1 > numberused:
                        GreenFilledP1 +=1
                        LatestGreenNumberP1 = numberused
                if whichWhite == 2:
                    numberused = WD2 + GD
                    if LatestGreenNumberP1 > numberused:
                        GreenFilledP1 +=1
                        LatestGreenNumberP1 = numberused
                if numberused == 2 and GreenFilledP1 >= 5:
                    GreenLocked = True
                    P1rowslocked += 1    
                GreenUsed = True
            if move == "Blue" and BlueLocked == False:
                whichWhite = int(input("which white dice (1 or 2)"))
                if whichWhite == 1:
                    numberused = WD1 + BD
                    if LatestBlueNumberP1 > numberused:
                        BlueFilledP1 +=1
                        LatestBlueNumberP1 = numberused
                if whichWhite == 2:
                    numberused = WD2 + BD
                    if LatestBlueNumberP1 > numberused:
                        BlueFilledP1 +=1
                        LatestBlueNumberP1 = numberused
                if numberused == 2 and BlueFilledP1 >= 5:
                    BlueLocked = True
                    P1rowslocked += 1
                BlueUsed = True
            
        RedUsed = False
        YellowUsed = False
        GreenUsed = False
        BlueUsed = False
        WhiteUsed = False
        move = "[placeholder]"
        
    elif player1action == "no":
        print("Penalty!")
        Player1Lives -= 1
        Player1Penalties += 1
    
    internationalwhitedice = input("Player 2 do you want to use the white dice? ")
    if internationalwhitedice == "yes":
        numberused = WD1+WD2
        colour = input("What colour would you like to put it on")
        if colour == "Red" and numberused > LatestRedNumberP2 and RedLocked == False:
            RedFilledP2 += 1
            LatestRedNumberP2 = numberused
            if numberused == 12 and RedFilledP2 >= 5:
                RedLocked = True
                P2rowsLocked += 1
        if colour == "Yellow" and numberused > LatestYellowNumberP2 and YellowLocked == False:
            YellowFilledP2 += 1
            LatestYellowNumberP2 = numberused
            if numberused == 12 and YellowFilledP2 >= 5:
                YellowLocked = True
                P2rowsLocked += 1
        if colour == "Green" and numberused < LatestGreenNumberP2 and GreenLocked == False:
            GreenFilledP2 += 1
            LatestGreenNumberP2 = numberused
            if numberused == 2 and GreenFilledP2 >= 5:
                GreenLocked = True
                P2rowsLocked += 1
        if colour == "Blue" and numberused < LatestBlueNumberP2 and BlueLocked == False:
            BlueFilledP2 += 1
            LatestBlueNumberP2 = numberused
            if numberused == 2 and BlueFilledP2 >= 5:
                BlueLocked = True
                P2rowsLocked += 1
        
    intialrolls()
    print("White dice =",WD1,WD2)
    print("Red Dice = ",RD)
    print("Green dice =",GD)
    print("Blue dice =", BD)
    print("Yellow dice =", YD)
    player2action = input("Do you want to use dice player 2")
    printBoard()
    if player2action == "Yes" and Player2Lives != 0:
        while move != "none":
            move = input("What colour do you want to do first: ")
            if move == "White" and WhiteUsed == False:
                numberused = WD1+WD2
                colour = input("What colour would you like to put it on")
                if colour == "Red" and numberused > LatestRedNumberP2 and RedLocked == False:
                    RedFilledP2 += 1
                    LatestRedNumberP2 = numberused
                    if numberused == 12 and RedFilledP2 >= 5:
                        RedLocked = True
                        P2rowsLocked += 1
                if colour == "Yellow" and numberused > LatestYellowNumberP2 and YellowLocked == False:
                    YellowFilledP2 += 1
                    LatestYellowNumberP2 = numberused
                    if numberused == 12 and YellowFilledP2 >= 5:
                        YellowLocked = True
                        P2rowsLocked += 1
                if colour == "Green" and numberused < LatestGreenNumberP2 and GreenLocked == False:
                    GreenFilledP2 += 1
                    LatestGreenNumberP2 = numberused
                    if numberused == 2 and GreenFilledP2 >= 5:
                        GreenLocked = True
                        P2rowsLocked += 1
                if colour == "Blue" and numberused < LatestBlueNumberP2 and BlueLocked == False:
                    BlueFilledP2 += 1
                    LatestBlueNumberP2 = numberused
                    if numberused == 2 and BlueFilledP2 >= 5:
                        BlueLocked = True
                        P2rowsLocked += 1
                WhiteUsed = True                
            if move == "Red" and RedLocked == False:
                whichWhite = int(input("which white dice (1 or 2)"))
                if whichWhite == 1:
                    numberused = WD1 + RD
                    if LatestRedNumberP2 < numberused:
                        RedFilledP2 +=1
                        LatestRedNumberP2 = numberused
                if whichWhite == 2:
                    numberused = WD2 + RD
                    if LatestRedNumberP2 < numberused:
                        RedFilledP2 +=1
                        LatestRedNumberP2 = numberused
                if numberused == 12 and RedFilledP2 >= 5:
                    RedLocked = True
                    P2rowsLocked += 1
                RedUsed = True
            if move == "Yellow" and YellowLocked == False:
                whichWhite = int(input("which white dice (1 or 2)"))
                if whichWhite == 1:
                    numberused = WD1 + YD
                    if LatestYellowNumberP2 < numberused:
                        YellowFilledP2 +=1
                        LatestYellowNumberP2 = numberused
                if whichWhite == 2:
                    numberused = WD2 + YD
                    if LatestYellowNumberP2 < numberused:
                        YellowFilledP2 +=1
                        LatestYellowNumberP2 = numberused
                if numberused == 12 and YellowFilledP2 >= 5:
                    YellowLocked = True
                    P2rowsLocked += 1
                YellowUsed = True
            
            if move == "Green" and GreenLocked == False:
                whichWhite = int(input("which white dice (1 or 2)"))
                if whichWhite == 1:
                    numberused = WD1 + GD
                    if LatestGreenNumberP2 > numberused:
                        GreenFilledP2 +=1
                        LatestGreenNumberP2 = numberused
                if whichWhite == 2:
                    numberused = WD2 + GD
                    if LatestGreenNumberP2 > numberused:
                        GreenFilledP2 +=1
                        LatestGreenNumberP2 = numberused
                if numberused == 2 and GreenFilledP2 >= 5:
                    GreenLocked = True
                    P2rowsLocked += 1
                GreenUsed = True
            if move == "Blue" and BlueLocked == False:
                whichWhite = int(input("which white dice (1 or 2)"))
                if whichWhite == 1:
                    numberused = WD1 + BD
                    if LatestBlueNumberP2 > numberused:
                        BlueFilledP2 +=1
                        LatestBlueNumberP2 = numberused
                if whichWhite == 2:
                    numberused = WD2 + BD
                    if LatestBlueNumberP2 > numberused:
                        BlueFilledP2 +=1
                        LatestBlueNumberP2 = numberused
                if numberused == 2 and BlueFilledP2 >= 5:
                        BlueLocked = True
                        P2rowsLocked += 1
                BlueUsed = True
        
        RedUsed = False
        YellowUsed = False
        GreenUsed = False
        BlueUsed = False
        WhiteUsed = False
        move = "[placeholder]"
    elif player2action == "no": 
        print("Penalty!")
        Player2Lives -= 1
        Player2Penalties += 1
    internationalwhitedice = input("Player 1 do you want to use the white dice? ")
    if internationalwhitedice == "yes":
        numberused = WD1+WD2
        colour = input("What colour would you like to put it on")
        if colour == "Red" and numberused > LatestRedNumberP1 and RedLocked == False:
            RedFilledP1 += 1
            LatestRedNumberP1 = numberused
            if numberused == 12 and RedFilledP1 >= 5:
                RedLocked = True
                P1rowslocked += 1
        if colour == "Yellow" and numberused > LatestYellowNumberP1 and YellowLocked == False:
            YellowFilledP1 += 1
            LatestYellowNumberP1 = numberused
            if numberused == 12 and YellowFilledP1 >= 5:
                YellowLocked = True
                P1rowslocked += 1
        if colour == "Green" and numberused < LatestGreenNumberP1 and GreenLocked == False:
            GreenFilledP1 += 1
            LatestGreenNumberP1 = numberused
            if numberused == 2 and GreenFilledP1 >= 5:
                GreenLocked = True
                P1rowslocked += 1
        if colour == "Blue" and numberused < LatestBlueNumberP1 and BlueLocked == False:
            BlueFilledP1 += 1
            LatestBlueNumberP1 = numberused
            if numberused == 2 and BlueFilledP1 >= 5:
                BlueLocked = True
                P1rowslocked += 1

def printBoard():
    print("--- Current Board ---")
    print("Red:    P1 latest:", LatestRedNumberP1, "| P2 latest:", LatestRedNumberP2)
    print("Yellow: P1 latest:", LatestYellowNumberP1, "| P2 latest:", LatestYellowNumberP2)
    print("Green:  P1 latest:", LatestGreenNumberP1, "| P2 latest:", LatestGreenNumberP2)
    print("Blue:   P1 latest:", LatestBlueNumberP1, "| P2 latest:", LatestBlueNumberP2)
    print("P1 Penalties:", Player1Penalties, "| P2 Penalties:", Player2Penalties)
    print("---------------------")
                
def endgame():
    global RedLocked,YellowLocked,GreenLocked,BlueLocked
    global Player1Lives, Player1Penalties
    global Player2Lives, Player2Penalties 
    global RedFilledP1, YellowFilledP1, GreenFilledP1, BlueFilledP1
    global RedFilledP2, YellowFilledP2, GreenFilledP2, BlueFilledP2
    RedScoreP1 = (RedFilledP1 * (RedFilledP1 + 1)) // 2
    YellowScoreP1 = (YellowFilledP1 * (YellowFilledP1 + 1)) // 2
    GreenScoreP1 = (GreenFilledP1 * (GreenFilledP1 + 1)) // 2
    BlueScoreP1 = (BlueFilledP1 * (BlueFilledP1 + 1)) // 2

    RedScoreP2 = (RedFilledP2 * (RedFilledP2 + 1)) // 2
    YellowScoreP2 = (YellowFilledP2 * (YellowFilledP2 + 1)) // 2
    GreenScoreP2 = (GreenFilledP2 * (GreenFilledP2 + 1)) // 2
    BlueScoreP2 = (BlueFilledP2 * (BlueFilledP2 + 1)) // 2

    P1Total = RedScoreP1 + YellowScoreP1 + GreenScoreP1 + BlueScoreP1 - (Player1Penalties * 5)
    P2Total = RedScoreP2 + YellowScoreP2 + GreenScoreP2 + BlueScoreP2 - (Player2Penalties * 5)
    
    if P1Total > P2Total:
        print("Player 1 wins!")
    if P2Total > P1Total:
        print("Player 2 wins!")
    if P2Total == P1Total:
        print("It's a Draw!")

globalValues()
while P1rowslocked < 2 and P2rowsLocked < 2:
    gameplay()
endgame()