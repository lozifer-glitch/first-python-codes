first_number = float(input("first: "))
chosen_cal = input("chosen cal: ")
second_number = float(input("second: "))

if chosen_cal == "+":
    int_number = first_number + second_number
elif chosen_cal == "-":
    int_number = first_number - second_number
elif chosen_cal == "*":
    int_number = first_number * second_number
elif chosen_cal == "/":
    if second_number != 0:
        pass
    else:
        print("nice try!")
        exit()
    int_number = first_number / second_number

elif chosen_cal == "^":
    int_number =  first_number ** second_number
elif chosen_cal == "**":
    int_number = first_number ** second_number


print("the sum is: ", int_number)


























