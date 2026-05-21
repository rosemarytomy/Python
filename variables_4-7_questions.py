#Ask the user for their marks in 3 subjects.
#Calculate the total and avg.marks.
s=float(input("Marks of science - "))
m=float(input("Marks of Mathematics - "))
e=float(input("Marks of English - "))
total_marks=s+m+e
avg_mark=total_marks/3
print(f"Your total marks is {total_marks} and the average obtained is {avg_mark}")

#Ask the user ther firstname and favourite animal.
#Create a funny username using both the variables.
f_name=input("Enter your firstname - ")
f_animal=input("Enter your favourite animal - ")
print(f"Your username is {f_name}{f_animal}")

#Ask the user for the length and breadth of a rectangle.
#Calculate the area and perimeter.
l=float(input("Enter the length of your rectangle in cm - "))
b=float(input("Enter the breadth of your rectangle in cm - "))
area=l*b
perimeter=2*(l+b)
print(f"The area of the rectangle is {area}cm and perimeter is {perimeter}cm")

#Ask the user for their monthly pocket money and savings percentage.
#Calculate how much money they save each month 
p_money=float(input("How much is your monthly pocket money? - Rs."))
s_percentage=float(input("can you tell me your monthly savings percentage?"))
print(f"{s_percentage}%")
savings_per_month=(s_percentage/100)*p_money
print(f"So you save a total of Rs.{savings_per_month} per month.")

#Ask the user their height in centimeters. Convert it into meters.
h=float(input("Can you tell me your height in cm? - "))
cm_to_m=h/100
print(f"Your height in m is {cm_to_m}m.")

#Ask the user the price of one chocolate and the number of chocolates bought. 
#Calculate the total cost.
cost=float(input("Tell me the cost of one chocolate - "))
n=int(input("enter the number of chocolates you bought - "))
total_cost=cost*n
print(f"The total cost is {total_cost}")

#Ask the user for their name and age. 
#Print a sentence saying how old they'll be after 5 years.
name=input("What is your name? - ")
age=int(input("Can you tell me how old are you? - "))
age_after_5=age+5
print(f"Hello {name}, you will {age_after_5} years old after 5 years.")