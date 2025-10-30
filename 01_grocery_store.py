# Grocery Store Application

# Inventory with categories, products, prices, and stock
inventory = {
    "Fruits": {
        "Apple": {"price": 3.0, "stock": 50},
        "Banana": {"price": 1.0, "stock": 100},
        "Orange": {"price": 2.5, "stock": 75},
        "Grapes": {"price": 4.0, "stock": 40},
        "Mango": {"price": 5.0, "stock": 30},
    },
    "Meat": {
        "Chicken": {"price": 8.0, "stock": 20},
        "Beef": {"price": 12.0, "stock": 15},
        "Pork": {"price": 10.0, "stock": 25},
        "Lamb": {"price": 15.0, "stock": 10},
        "Turkey": {"price": 9.0, "stock": 18},
    },
    "Vegetables": {
        "Carrot": {"price": 1.5, "stock": 60},
        "Potato": {"price": 1.0, "stock": 80},
        "Tomato": {"price": 2.0, "stock": 70},
        "Onion": {"price": 1.2, "stock": 90},
        "Broccoli": {"price": 3.0, "stock": 40},
    },
    "Seafood": {
        "Salmon": {"price": 20.0, "stock": 10},
        "Shrimp": {"price": 15.0, "stock": 12},
        "Crab": {"price": 25.0, "stock": 8},
        "Lobster": {"price": 30.0, "stock": 5},
        "Tuna": {"price": 18.0, "stock": 14},
    },
}

# Cart to store selected items
cart = {}

# Function to display inventory
def display_inventory():
    print("\nAvailable Products:")
    for category, products in inventory.items():
        print(f"\n{category}:")
        for product, details in products.items():
            print(f"  {product} - ${details['price']} per kg (Stock: {details['stock']} kg)")

# Function to add items to the cart
def add_to_cart():
    category = input("\nEnter category (Fruits, Meat, Vegetables, Seafood): ").capitalize()
    if category not in inventory:
        print("Invalid category. Please try again.")
        return

    product = input("Enter product name: ").capitalize()
    if product not in inventory[category]:
        print("Invalid product. Please try again.")
        return

    try:
        quantity = float(input("Enter quantity in kg: "))
        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return
    except ValueError:
        print("Invalid quantity. Please enter a number.")
        return

    if quantity > inventory[category][product]["stock"]:
        print("Insufficient stock. Please try again.")
        return

    # Update inventory and cart
    inventory[category][product]["stock"] -= quantity
    if product in cart:
        cart[product]["quantity"] += quantity
        cart[product]["price"] += quantity * inventory[category][product]["price"]
    else:
        cart[product] = {
            "quantity": quantity,
            "price": quantity * inventory[category][product]["price"],
        }

    print(f"{quantity} kg of {product} added to the cart.")

# Function to display cart
def display_cart():
    if not cart:
        print("\nYour cart is empty.")
        return

    print("\nYour Cart:")
    total_price = 0
    for product, details in cart.items():
        print(f"  {product} - {details['quantity']} kg - ${details['price']:.2f}")
        total_price += details["price"]

    print(f"\nTotal Price: ${total_price:.2f}")

# Main program loop
def main():
    while True:
        print("\nWelcome to the Grocery Store!")
        print("1. View Inventory")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            display_inventory()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            display_cart()
        elif choice == "4":
            print("Thank you for shopping with us!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()