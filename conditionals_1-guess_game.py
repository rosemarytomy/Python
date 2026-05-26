import random
number=random.randint(1,100)
print("Guess any number between 1 and 100")
attempts=0
while True:
 n=int(input("Guess the number: "))
 attempts+=1
 if n<number:
    print("higher")
 elif n>number:
    print("lower")
 else:
    print("Congrajulation you guessed it right!!!")
    print(f"Attempts:{attempts}")
    break


