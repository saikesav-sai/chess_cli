def take_user_input():
    print("Enter Move",end=" ")
    text=input()
    
    if text=='q': return 'q'

        
    print(text)
    soruce,distination=text.split(" ")
    return soruce,distination