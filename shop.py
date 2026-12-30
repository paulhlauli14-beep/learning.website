print("=== Welcome to stones shopping centre ===")

categories = ["Electronics", "Food"]
products = {
    "Electronics": {
        "1": {"name": "laptop", "price": 17000},
        "2": {"name": "samsung", "price": 15000},
        "3": {"name": "iphone", "price": 12000},
        "4": {"name": "macbook", "price": 20000},
        "5": {"name": "dell", "price": 18000},
        "6": {"name": "lenovo", "price": 16000},
        "7": {"name": "asus", "price": 14000},
        "8": {"name": "hp", "price": 13000},
        "9": {"name": "acer", "price": 11000},
        "10": {"name": "headphones", "price": 190},
        "11": {"name": "playstation3", "price": 30000},
        "12": {"name": "XBox", "price": 40000},
        "13": {"name": "Apple vision pro", "price": 14500},
        "14": {"name": "Apple watch", "price": 17000},
        "15": {"name": "Tv", "price": 20000},
    },
    "Food": {
        "1": {"name": "bread", "price": 20},
        "2": {"name": "milk", "price": 30},
        "3": {"name": "eggs", "price": 15},
        "4": {"name": "chicken", "price": 80},
        "5": {"name": "rice", "price": 40},
        "6": {"name": "chips", "price": 100},
    },
}

item_count = sum(len(category_items) for category_items in products.values())
print(f"Loaded {item_count} items in the shop.")

users = {}  # email -> password (temporary in-memory account storage)

for category in categories:
    print(f"\n{category}: ")
    for item_id, info in products[category].items():
        print(f"{item_id}. {info['name']} - R{info['price']:.2f}")

choice = input("\nEnter the category and item number (for example, Food 2): ").strip()
try:
    chosen_category, item_id = choice.rsplit(maxsplit=1)
except ValueError:
    print("Invalid selection. Use a category name and item number.")
else:
    chosen_category = chosen_category.title()
    if chosen_category not in products:
        print("That category is not available.")
    elif item_id not in products[chosen_category]:
        print("That item number is not available in this category.")
    else:
        item = products[chosen_category][item_id]
        print(f"You selected: {item['name']} (R{item['price']:.2f})")

        action = input("Type 'buy' to continue or 'exit' to leave: ").strip().lower()
        print(f"Action chosen: {action}")

        if action == "buy":
            mode = input("Type 'login' or 'signup': ").strip().lower()
            email = input("Email: ").strip()
            password = input("Password: ").strip()

            approved = False
            if mode == "signup":
                users[email] = password
                approved = True
                print(f"Account created for {email}. Buying {item['name']}!")
            elif mode == "login" and users.get(email) == password:
                approved = True
                print(f"Welcome back, {email}. Buying {item['name']}!")
            else:
                print("Login failed. Check your credentials or sign up.")

            if approved:
                print(f"Purchase approved: {item['name']} for R{item['price']:.2f}")


            