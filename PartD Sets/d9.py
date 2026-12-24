#task9


x = {1, 2, 3, 4}
y = {3, 4, 5}
u = x.union(y)
print(len(u), len(x))
x.intersection_update(y)
result = list(x)
result.sort()
print(result)