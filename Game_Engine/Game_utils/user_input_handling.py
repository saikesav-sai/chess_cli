def take_user_input():
    print("Enter Move",end=" ")
    text=input()
    
    # if input q then exit the program
    if text=='q':
        exit(0)

    soruce,distination=text.split(" ")
    return soruce,distination