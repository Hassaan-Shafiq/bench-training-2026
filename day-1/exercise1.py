
name = input("Enter your name: ")
age = input("Enter your age: ")
cofee= input("Do you drink cofee? y/n: ")
drink_cofee= False

if cofee == "y":
    drink_cofee = True
    print("Hi "+ name + " you are " + str(age) + " years old and you drink cofee")
else:
    drink_cofee = False
    print("Hi "+ name + " you are " + str(age) + " years old and you do not drink cofee")

years_left_until_retirement = 60 - int(age)

print("Years left until retirement: " + str(years_left_until_retirement))

if drink_cofee:
    daily_cofee_budget = 150 * 3
    weekly_cofee_budget = daily_cofee_budget * 7
    print("Your weekley cofee budget is: " + str(weekly_cofee_budget))
