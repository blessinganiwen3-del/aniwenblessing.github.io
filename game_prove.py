#
# Adventure game
#
# By sis. Blessing 
#

print("intro story")

decision = input (" RUN or HIDE? ")

#level1 A
if decision.upper() == "RUN":
    print("You run")
    decision = input(" JUMP or DUCK ")
     
    #level A.1
    if decision.upper() == "JUMP":
        print("You jump")
         
        decision =input("PUNCH, KICK, SLAP? ")
        if decision.upper() == "PUNCH":
            print("You punch, but miss, and you die")
         
        elif decision.upper() == "KICK":
           print("You kick the bear, and he goes home cring, You live")
           
        elif decision.upper() == "SLAP":
           print(" Why would you slap a bear")
    
    #LevelA.2
    elif decision.upper() == "DUCK":
        print(" You duck")
        decision =input("SCREAM OR SILENT")
        
        if decision.upper() == "SCREAM":
            print("You startle back away from the snake and it bites you, and you die")
            
        elif decision.upper() == "SILENT":
            print("You silently back away from the snake, and live")
        else:
            print("You die")
    else:
        print("You die")

#level1 B
elif decision.upper() == "HIDE":
    print("You hide")
    decision =input("SLEEP OR SNACK")
    
    #B.1
    if decision.upper() == "SLEEP":
        print("You sleep")
        decision =input("HOME OR MOVIE? ")
        
        if decision.upper() == "HOME":
            print("You go home")
            
        elif decision.upper() == "MOVIE":
          print(" You go to a movie, but it wasn't that good.....")
        else:
            print("you die")
 
    #B.2    
    elif decision.upper() == "SNACK":
        print("You snack")
        decision =input("DRINK OR GO OUT? ")
        
        if decision.upper() == "DRINK":
            print("You have a tasty drink, and feel refreshed")
            
        elif decision.upper() == "GO OUT":
            print("Wrong choice, just as you went out, you got bitten. Better luck next time")
        else:
          print("You die")
    else:
        print("you die")
else:
    print("you die")
    