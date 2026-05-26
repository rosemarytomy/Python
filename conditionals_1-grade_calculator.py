subject=input("Subject Name - ")
marks=int(input("Enter your marks - "))
if marks>=91 and marks<100:
    print("You got an O!")
elif marks>=81 and marks<91:
    print("You got an A+!")
elif marks>=71 and marks<81:
    print("You got an A!")
elif marks>=66 and marks<71:
    print("You got an B+!")
elif marks>=61 and marks<66:
    print("You got an B!")
elif marks>=56 and marks<61:
    print("You got an C+!")
elif marks>=51 and marks<56:
    print("You got an C!")
else:
    print("You failed!")