import csv

total_value = 0
out_of_stock = []

with open("products.csv", "r", encoding="utf-8") as file:
    products = csv.DictReader(file)

    for product in products:
        name = product["name"]
        price = float(product["price"])
        quantity = int(product["quantity"])

        total_value += price * quantity

        if quantity == 0:
            out_of_stock.append(name)

print("Umumy baha:", total_value, "TMT")

print("Gutaran harytlar:")

for name in out_of_stock:
    print(name)
