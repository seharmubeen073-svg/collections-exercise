#task6

cricket = {"Ali", "Sara", "Hamza", "Usman"}
hockey = {"Usman", "Bilal", "Sara"}
both = list(cricket.intersection(hockey))
both.sort()
print(both)
only_one = list(cricket.symmetric_difference(hockey))
only_one.sort()
print(only_one)