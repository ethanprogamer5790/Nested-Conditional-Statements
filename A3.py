print("Select your ride: ")
print("1. Bike")
print("2. Car")

# take input of number 1 or 2
#select your ride
choice = int(input("Enter your choice: ") )

#User entering option 1
if( choice == 1): 
    print("What type of bike? ")
    print("1.Scooty\n")
    print("2.Scooter\n")
# conndition for selecting the type of bike
    choice2=int(input("Enter your choice2: "))
    if choice2==1:
        print("You have selected scooty")
    else:
        print("you have selected scooter")

# user entering option 2
elif( choice == 2):
    print("What type of car? ")
    print("1.Sedan")
    print("2.XUV")
    choice3 = int(input("Enter your choice3: "))
    # condition for selecting the type of car
    if choice3==1:
        print("You have selected sedan")
    else:
        print("you have selected XUV")

else:
    print("Wrong choice!")