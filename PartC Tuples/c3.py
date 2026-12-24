#task3
#unpack the record
record = ("BSCS_12", "Sara", 20, "Multan", "A")
roll, name, *rest = record
print(roll, name, rest)
first, *middle, last = (5, 10, 15, 20)
print(first, middle, last)