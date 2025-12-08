def process_prices(prices, discount_percent):
    if prices > 0:
        result = prices - (prices * discount_percent / 100)
        return result
    else:
        return "None"
old_prices = [1000, -50, 300, 0, 500]
new_prices = []
for i in old_prices:
    calculation = process_prices(i, 20)
    if calculation != "None":
        new_prices.append(calculation)
    else:
        continue
print(new_prices)