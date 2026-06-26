def count_duplicate_products(names, prices, weights):
    seen = set()
    duplicates = 0
    for name, price, weight in zip(names, prices, weights):
        product = (name, price, weight)
        if product in seen:
            duplicates += 1
        else:
            seen.add(product)
    return duplicates

names = ["ball", "bat", "glove", "glove", "glove"]
prices = [2, 3, 1, 2, 1]
weights = [2, 5, 1, 1, 1]

print(count_duplicate_products(names, prices, weights))