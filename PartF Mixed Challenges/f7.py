#task7


visited = ("Lahore", "Multan", "Lahore", "Quetta", "Multan")
print(len(visited))
cities = set(visited)
print(len(cities))
print(visited.count("Lahore"))
city_dict = dict.fromkeys(visited, True)
print(city_dict)