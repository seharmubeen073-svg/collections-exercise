#task5
#Two clubs

cricket = {"Ali", "Sara", "Hamza", "Usman"}
hockey = {"Usman", "Bilal", "Sara"}

print(len(cricket.union(hockey)))
print(len(cricket.intersection(hockey)))
print(len(cricket - hockey))
print(len(hockey - cricket))
print(len(cricket.symmetric_difference(hockey)))