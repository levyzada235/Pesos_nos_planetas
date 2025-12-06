
weight = float(input("What's your Earth weight? "))
number = int(input("Enter a number (1-7): "))

if number == 1:
  planet = ("Mercury")
elif number == 2:
  planet = ("Venus")
elif number == 3:
  planet = ("Mars")
elif number == 4:
  planet = ("Jupiter")
elif number == 5:
  planet = ("Saturn")
elif number == 6:
  planet = ("Uranus")
elif number == 7:
  planet = ("Neptune")


if number == 1:
  relative_gr = 0.38
elif number == 2:
  relative_gr = 0.91
elif number == 3:
  relative_gr = 0.38
elif number == 4:
  relative_gr = 2.53
elif number == 5:
  relative_gr = 1.07
elif number == 6:
  relative_gr = 0.89
elif number == 7:
  relative_gr = 1.14
else:
  print('Invalid planet number')

destination_weight = weight * relative_gr

print(f"Your weight on {planet} is {destination_weight}!")
