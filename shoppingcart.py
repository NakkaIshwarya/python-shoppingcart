class Product:
    def __init__(self, name, price, dealprice, ratings):
        self.name = name
        self.price = price
        self.dealprice = dealprice
        self.ratings = ratings
        self.you_save = price - dealprice

    def display_product_details(self):
        print("Product:", self.name)
        print("Price:", self.price)
        print("Deal Price:", self.dealprice)
        print("You Saved:", self.you_save)
        print("Ratings:", self.ratings)


class ElectronicItem(Product):
    def set_warranty(self, months):
        self.warranty_months = months

    def get_warranty(self):
        print(f"Warranty for {self.name}: {self.warranty_months} months")


class GroceryItem(Product):
    pass

class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def additem(self,product,quantity):
        self.items.append((product,quantity))
        print(f"Added {quantity} x {product.name} into cart.")
        
    def removeitem(self,productname):
        i=0 
        while i < len(self.items):
            if self.items[i][0].name == productname:
                self.items.pop(i)
                print(f"Removed {productname} from cart.")
                return
            i+=1
        print('Item not found in cart.')
            
    def viewcart(self):
        if len(self.items) == 0:
            print("Your cart is empty")
            return 
        else:
            print("\n-----CART ITEMS-----")
            for product,quantity in self.items:
                print(f"Quantity = {quantity} | Product: {product.name} | Deal Price = ₹{product.dealprice} each")
    
    def get_totalamount(self):
        total = 0 
        for product,quantity in self.items:
            total += product.dealprice * quantity
        print("--------------------------------------")
        print(f"Total Amount: ₹{total}")
        return total
    
    def get_total_savings(self):
        savings = 0 
        for product,quantity in self.items:
            savings += product.you_save * quantity 
        print(f"You saved up to ₹{savings:,.2f} on this order!")
        
    def checkout(self):
        total = self.get_totalamount()
        self.get_total_savings()
        print("\n🎉 Order placed successfully!")
        print(f"Total Bill: ₹{total}")
        self.items.clear()

laptop = ElectronicItem(f'Samsung Galaxy Book4 360 (15.6", Core Ultra 5)',100990,77990,4.5)
laptop.set_warranty(12)

rice = GroceryItem("Rice Bag", 1200, 950, 4.0)

oil = GroceryItem("Sunflower Oil", 180, 150, 4.1)

cart = ShoppingCart()
cart.additem(laptop,1)
cart.additem(rice,3)
cart.additem(oil,5)

cart.viewcart()
cart.checkout()