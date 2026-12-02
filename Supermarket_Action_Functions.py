def see_item():
    "hi"



def ask_buy_item(): 
    input("Would you like to buy an item? (yes/no) ").strip().lower()

def purchase_item(item, user_cart):
    user_cart.append(item)
    print(f"{item.capitalize()} has been added to your cart.")

