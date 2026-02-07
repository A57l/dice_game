import random as ran
print("-----WELCOME TO DICE GAME-----")
print("     ---TEST YOUR LUCK---")
sum1=0
sum2=0
r=1
def roll_dice():
    a=ran.randint(1,6)
    if a==6:
        print("you got 6 you get an extra chance")
        input("press enter to roll the dice")
        a=a+roll_dice()
    return a 
rounds=int(input("Enter the number of rounds you want to play: "))   
print()
while r <= rounds:
    input("player 1 press enter to roll the dice")
    n=roll_dice()
    print("player 1 you got: ",n)
    sum1=sum1+n
    print("player 1 current score is ",sum1,"\n")
    
    input("player 2 press enter to roll the dice")
    m=roll_dice()
    sum2=sum2+m
    print("player 2  you got: ",m)
    print("player 2 current score is ",sum2,"\n")
    
    r=r+1
    
if sum1>sum2:
    print("total score of player 1 is ",sum1,"and player2 is ",sum2)
    print("---player 1 wins!!---".upper())
else:
    print("total score of player 2 is ",sum2,"and player1 is ",sum1)
    print("---player 2 wins!!---".upper())
    