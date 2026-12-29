vehicle_type = input("Enter vehicle type: ")
fastag_active = True
is_national_holiday = False

if fastag_active == False:
    print("Double toll penalty applied: cash mode")

elif is_national_holiday == True:
    print("Festive waiver applied: half toll")

elif vehicle_type == "car":
    print("100 rupees")

elif vehicle_type == "SUV":
    print("150 rupees")

elif vehicle_type == "truck":
    print("300 rupees")

else:
    print("Invalid vehicle category")
