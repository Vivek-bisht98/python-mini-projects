rent= int(input("Enter your rent: "))
food_spent=int(input("Enter your total food and extra spends: "))
elec= int(input("Enter the Electricity(in units): "))
per_unit=int(input("Rate of Per Unit:"))
member= int(input("Enter the number of members: "))

total= (rent + food_spent + elec*per_unit)/member
print(total ,"per member")