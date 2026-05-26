#rock paper scissors game - 5 point
import random
choices=["rock", "paper", "scissors"]
your_score=0
computer_score=0
while your_score<5 and computer_score<5:
 you=input("you choose - ")
 computer=random.choice(choices)
 print(f"computer chose:{computer}")
 if you=="rock" and computer=="scissors":
    print("your win")
    your_score+=1
 elif you=="paper" and computer=="rock":
    print("your wins")
    your_score+=1
 elif you=="scissors" and computer=="paper":
    print("your win")
    your_score+=1
 elif you==computer:
    print("Its a tie")
 else:
    print("Computer wins")
    computer_score+=1
 print(f"score: you={your_score}  computer={computer_score}")
if your_score==5:
   print("GAME OVER!!!\nCongratulations YOU WIN :)")
else:
   print("GAME OVER!!!\nCOMPUTER WINS, Better Luck Next Time :)")