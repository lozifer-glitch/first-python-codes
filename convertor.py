weight = float(input("Enter your weight: "))
measure_unit=  str.upper(input("Enter your measure unit. (K)gs or (L)bs: "))

if measure_unit.startswith("K"):
    weight = weight * 2.2
    print("Your weight is", round(weight,2), "lbs")

elif measure_unit.startswith("L"):
    weight = weight / 2.2
    print("Your weight is", round(weight,2), "kg")

































