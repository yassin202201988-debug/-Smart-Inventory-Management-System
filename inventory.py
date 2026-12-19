def process_sales(stock, orders):
    for quantity in orders:
        print(f"Requested quantity: {quantity}")

        if quantity <= 0:
            print("Rejected: Invalid quantity")

        elif quantity > stock:
            print("Rejected: Insufficient stock")

        else:
            stock -= quantity
            print("Accepted: Sale completed")

        print(f"Remaining stock: {stock}")
        print("-" * 40)

    return stock


if __name__ == "__main__":
    stock = 100
    orders = [20, 0, -5, 90, 30]

    final_stock = process_sales(stock, orders)

    print(f"Final stock: {final_stock}")