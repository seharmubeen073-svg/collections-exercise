#task9


course = {
    "title": "Python",
    "fee": 5000
}

same = course
backup = course.copy()
same["fee"] = 6000
print(course["fee"], same["fee"], backup["fee"])