#task3


prices = {
    "rice": 180,
    "sugar": 160,
    "oil": 550,
    "flour": 120
}

print(max(prices.values()), min(prices.values()))
items = list(prices.keys())
items.sort()
print(items)