import random


def game():
    print("You are playing the game..")
    score=random.randit(1, 62)
    #fetch the hiscore
    with open("hiscore.txt") as f:
       hiscore=f.read()
       if(hiscore!=""):
          hiscore=int(hiscore)
        else: 
          hiscore=0


    print("Your score:{score}")
    if(score>hiscore): 
    #write this hiscore to this file
     
     return score