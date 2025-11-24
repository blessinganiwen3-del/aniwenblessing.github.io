"""
Short text adventure with 4 levels and hidden outcomes.
Added: A secret fourth level if you choose "whisper" at the right moment.
"""

print("You're lost in a cave. Three paths lie ahead: LEFT, RIGHT, or UP.")
choice1 = input().lower()

if choice1 == "left":
    print("You find a glowing key. A door appears with a lock. Use it? YES or NO")
    choice2 = input().lower()
    if choice2 == "yes":
        print("The door opens to a treasure room! You win!")
    elif choice2 == "no":
        print("You leave the key. A trap triggers! Game over.")
    else:
        print("You fumble. The path closes. Game over.")

elif choice1 == "right":
    print("A river blocks your way. You see a BRIDGE, a BOAT, or a LADDER.")
    choice2 = input().lower()
    if choice2 == "bridge":
        print("The bridge collapses! Game over.")
    elif choice2 == "boat":
        print("You row across and find a door. Knock or Open?")
        choice3 = input().lower()
        if choice3 == "knock":
            print("A voice says: 'Whisper my name.' What do you say?")
            choice4 = input().lower()
            if choice4 == "blessing":  # Hidden secret tied to your name!
                print("The door opens. You find your way home. YOU WIN!")
            else:
                print("The door stays shut. You're trapped. Game over.")
        elif choice3 == "open":
            print("A bear is inside. You run. Game over.")
        else:
            print("You hesitate. The river rises. Game over.")
    elif choice2 == "ladder":
        print("You climb to a ledge. A bird drops a map. Follow it? YES or NO")
        choice3 = input().lower()
        if choice3 == "yes":
            print("The map leads to sunlight. You escape! You win!")
        elif choice3 == "no":
            print("You fall off the ledge. Game over.")
        else:
            print("The bird flies away. You starve. Game over.")
    else:
        print("You stand still. The cave floods. Game over.")

elif choice1 == "up":
    print("You climb a vine to a hollow tree. Inside: a RING, a BOOK, or SILENCE.")
    choice2 = input().lower()
    if choice2 == "ring":
        print("You put it on. You vanish. Game over.")
    elif choice2 == "book":
        print("It reads: 'The only way out is to whisper.'")
        print("What do you whisper?")
        choice3 = input().lower()
        if choice3 == "blessing":
            print("The tree opens. You step into daylight. YOU WIN!")
        else:
            print("The book burns. Darkness takes you. Game over.")
    elif choice2 == "silence":
        print("You stay quiet. A hidden door opens. You escape. You win!")
    else:
        print("You make noise. A bat swarm attacks. Game over.")

else:
    print("You sit down. The cave swallows you. Game over.")
