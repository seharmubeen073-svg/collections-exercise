#task1

result = {
    "name": "Hamza",
    "subjects": ["Eng", "Maths", "CS"],
    "marks": (80, 90, 85)
}

print(result["name"].upper())
print(len(result["subjects"]))
print(result["subjects"][1])
print(sum(result["marks"]))

average = sum(result["marks"]) / len(result["marks"])
print(round(average, 2))
