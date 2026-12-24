#task1
# Remove duplicates

rolls = [101, 102, 101, 103, 102, 104]

roll_set = set(rolls)
print(len(rolls), len(roll_set))
roll_list = list(roll_set)
roll_list.sort()
print(roll_list)