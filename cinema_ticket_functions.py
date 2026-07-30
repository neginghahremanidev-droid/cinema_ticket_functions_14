

def  cinema_ticket_functions(user_age):
    if user_age <=5:
         return " your ticket is free"
    elif user_age <=12:
         return "your ticket is 50 tomans"
    else:
         return "your ticket is 100 tomans"
while True:
    age = input("enter your age (or type 'end' to exit" )
    if age.lower() == "end":
        break
    age = int(age)

print(cinema_ticket_functions(age))