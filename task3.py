items = [
    {"name": "Book", "price": 15, "qty": 2},
    {"name": "Pen", "price": 5, "qty": 3},
]


class PixelsStore:
    def __init__(self):
        self.items = [] # creates an empty list.


    # The Function to Add an item to the cart

    def add_item(self, name, price, qty=1):
        # with this for loop, we check if the item already exist in the cart, if the item is in the cart, increment the quantity. 
        for item in self.items:
            if item["name"] == name:
                item["qty"] += qty # here is where we do the increment if the qty provided is less than what is being added
            
        self.items.append({"name": name, "price": price, "qty": qty}) 



    # Function to remove an item from the cart by name

    def remove_item(self, name):
        new_items = [] # this creates an empty list
        for item in self.items: 
            if item["name"] != name: # checks if the name provided is in the list. if it is, do not add it to the new_items list created
                new_items.append(items)
        
        self.items = new_items # initialise the new_items as the items list, leaving out the item name that was provided. 



    # The function to calculate the total

    def get_total(self): 
        total = 0
        for item in self.items:
            total += item["price"] * item["qty"] 

        # This statement checks if the total is above 100. if it is, the 10% discount is added here!
        if total > 100:
            total *= 0.9

        return total
    




# here the class is declared
cart = PixelsStore()

# This for loop populates the empty list that was created inside the cart.
for item in items:
    cart.add_item(item["name"], item["price"], item["qty"])


cart.add_item("Cup", 5, 1)


cart.remove_item("Cup")

print("Cart contents:", cart.items)
print("Total price:", cart.get_total())


