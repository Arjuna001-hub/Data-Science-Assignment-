menu = {
    1: ("Momo", 180),
    2: ("Chowmein", 150),
    3: ("Thakali Set", 450),
    4: ("Lassi", 120)
}

orders = [
    "1:2,4:2",
    "3:1,1:1,9:3",
    "2:3,1:2,4:1"
]

items_sold = {}
invalid_codes = []

total_collection = 0

for i, order in enumerate(orders, start=1):

    subtotal = 0

    for item in order.split(","):

        code, quantity = item.split(":")
        code = int(code)
        quantity = int(quantity)

        if code not in menu:
            invalid_codes.append(code)
            continue

        name, price = menu[code]

        subtotal += price * quantity

        items_sold[name] = items_sold.get(name, 0) + quantity

    service = subtotal * 0.10
    vat = (subtotal + service) * 0.13

    bill = subtotal + service + vat

    print(
        f"Table {i}: subtotal Rs {subtotal}, "
        f"bill with service + VAT Rs {bill:.2f}"
    )

    total_collection += bill

best_seller = max(items_sold, key=items_sold.get)

print("Items sold:", items_sold)
print("Best seller:", best_seller, "| Invalid codes:", invalid_codes)
print(f"Day's collection: Rs {total_collection:.2f}")