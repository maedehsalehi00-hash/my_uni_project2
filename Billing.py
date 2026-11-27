
from Order import orders


def calculate_total():
    total = 0

    for order in orders:
        total += order["price"] * order["quantity"]

    return total


def calculate_discount(total):
    if total > 1000000:
        discount = total * 0.10
    else:
        discount = 0

    return discount


def print_invoice():
    if len(orders) == 0:
        print("No orders to print!")
        return

    print("\n========== Invoice ==========")

    for order in orders:
        product_total = order["price"] * order["quantity"]

        print(f"Product: {order['product']}")
        print(f"Quantity: {order['quantity']}")
        print(f"Price: {product_total:,} toman")
        print("-----------------------------")

    total = calculate_total()
    discount = calculate_discount(total)
    final_price = total - discount

    print(f"Total: {total:,.0f} toman")
    print(f"Discount: {discount:,.0f} toman")
    print(f"Final Price: {final_price:,.0f} toman")

    print("=============================")
