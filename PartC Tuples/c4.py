#task4

#Update a fixed tuple

prices = (250, 400, 150)
price_list = list(prices)
price_list[1] = 450
prices = tuple(price_list)
print(prices)
prices += (600,)
print(prices)