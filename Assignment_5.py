name = input("Enter Applicant's name: ")
age = int(input("Enter your age: "))
gender = input("Enter gender (Male/Female): ")

if age < 18 or age > 50:
    print("Not eligible for employment")

else:
    if gender == "Male":
        if age < 25:
            print("Placed in Customer Care Department")
        elif age < 45:
            print("Placed in Engineering Department")
        else:
            print("Placed in Security Department")

    elif gender == "Female":
        if age < 31:
            print("Placed in Customer Care Department")
        else:
            print("Placed in Admin")

    else:
        print("Invalid gender input")