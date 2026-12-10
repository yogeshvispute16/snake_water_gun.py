import random
# 1 for snake 
# -1  for water 
# 0 for the gun 

computer=random.choice([1,-1,0])
yourstr = input("enter your choice :")
yourdict={"s":1,"w":-1,"g":0}
reversedict= {1:"snake",-1:"water",0:"gun"}

you= yourdict[yourstr]

print(f"you chose {reversedict[you]}\n computer chose {reversedict[computer]}")

if(computer==you):
    print("its is draw")
else:
    if(computer==1 and you==-1):
        print("you loss")
    elif(computer==1 and you==0):
        print("you win")
    elif(computer==-1 and you ==1):
        print("you win ")
    elif(computer==-1 and you==0):
        print("you loss")
    elif(computer==0 and you == 1):
        print("you loss")
    elif(computer==0 and you==-1):
        print("you win ")
    else:
       print("something went wrong")                    
            