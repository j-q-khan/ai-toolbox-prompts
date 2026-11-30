# Harbor Street Florist (made up): a practice file with one bug in it.
prices = {"roses": 4.50, "tulips": 3.00, "lilies": 5.25}
order = {"roses": 12, "tulip": 6, "lilies": 4}
total = 0
for flower in order:
    total = total + prices[flower] * order[flower]
print("Order total:", total)
