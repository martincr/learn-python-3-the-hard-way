from sys import exit

"""
Map:
    > North
        > West
        > East
        > North
            > South
"""

# North room
def north_room():
    print("You're in the north room. There's a door behind you. Which way to do you go?")
    
    choice = input("(Go direction)> ")

    if choice == "go south":
        start()
    else:
        print("You can't do that. Try typing 'go' and the compass direction you want to go in.")
    exit(0)


# West room
def west_room():
    print("You're in the west room. There's a door which you just came through to the east. Which way to do you go?")
    
    choice = input("(Go direction)> ")

    if choice == "go east":
        start()
    else:
        print("You can't do that. Try typing 'go' and the compass direction you want to go in.")


# East room
def east_room():
    print("You're in the east room. There's a door which you just came through to the west. Which way to do you go?")
    
    choice = input("(Go direction)> ")

    if choice == "go west":
        start()
    else:
        print("You can't do that. Try typing 'go' and the compass direction you want to go in.")


# End
def end(reason):
    print(reason, "Well done. The end!")
    exit(0)


# Start
def start():
    print("You are in a long, dark room.")
    print("There is a door to the north, a door to the west, and a door to the east.")
    print("Which way do you go?")

    choice = input("(Go direction)> ")

    if choice == "go north":
        north_room()
    elif choice == "go west":
        west_room()
    elif choice == "go east":
        east_room()
    else:
        print("You can't do that. Try typing 'go' and the compass direction you want to go in.")
        end("Sorry, that didn't work.")


start()