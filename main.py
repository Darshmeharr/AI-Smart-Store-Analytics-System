import numpy as np

products = []
quantities = []
prices = []

print("=== SMART STORE ANALYTICS SYSTEM ===")

while True:

    print("\n1. Add Product Sale")
    print("2. Show Analytics")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    # ADD PRODUCT
    if choice == "1":

        product = input("Enter product name: ")
        quantity = int(input("Enter quantity sold: "))
        price = float(input("Enter price per item: "))

        products.append(product)
        quantities.append(quantity)
        prices.append(price)

        print("Sale Added Successfully!")

    # SHOW ANALYTICS
    elif choice == "2":

        if len(products) == 0:
            print("No sales data available.")
            continue

        quantity_array = np.array(quantities)
        price_array = np.array(prices)

        revenue = quantity_array * price_array

        total_revenue = np.sum(revenue)
        total_items = np.sum(quantity_array)
        average_sale = np.mean(revenue)

        best_index = np.argmax(revenue)
        best_product = products[best_index]

        print("\n===== SALES ANALYTICS =====")
        print(f"Total Revenue: ₹{total_revenue}")
        print(f"Total Items Sold: {total_items}")
        print(f"Average Sale Value: ₹{average_sale:.2f}")
        print(f"Best Selling Product: {best_product}")

    # EXIT
    elif choice == "3":

        print("Exiting Program...")
        break

    else:
        print("Invalid Choice. Try Again.")