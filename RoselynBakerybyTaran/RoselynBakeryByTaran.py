import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import os
import webbrowser

class Product:
    def __init__(self, name, price_min, price_max=None):
        self.name = name
        if price_max is not None:
            self.price = f"{price_min} - {price_max}"
            self.price_value = (price_min + price_max) // 2
        else:
            self.price = price_min
            self.price_value = price_min

class BakeryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Roselyn Bakery - By Taran")
        self.root.geometry("1000x800")
        self.root.configure(bg="#FFF8F0")

        self.cart = []
        self.total = 0

        self.menu = self.create_menu()
        self.setup_gui()
        self.update_items(list(self.menu.keys())[0])
        self.show_welcome_popup()

    def show_welcome_popup(self):
        messagebox.showinfo("Welcome to Roselyn Bakery", "We're delighted to serve you delicious treats! EGGLESS & FRESH")

    def setup_gui(self):
        tk.Label(self.root, text="Roselyn Bakery", font=("Georgia", 24, "bold"), fg="#8B0000", bg="#FFF8F0").pack(pady=10)
        tk.Label(self.root, text="Freshly Baked Happiness!", font=("Comic Sans MS", 14), bg="#FFF8F0", fg="#444").pack(pady=2)

        frame = tk.Frame(self.root, bg="#FFF8F0")
        frame.pack(pady=20)

        tk.Label(frame, text="Select Category:", font=("Arial", 12), bg="#FFF8F0").grid(row=0, column=0, padx=10, pady=5, sticky='w')
        self.category_var = tk.StringVar()
        self.category_var.set("Choose")
        self.category_menu = ttk.OptionMenu(frame, self.category_var, *self.menu.keys(), command=self.update_items)
        self.category_menu.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame, text="Select Item:", font=("Arial", 12), bg="#FFF8F0").grid(row=1, column=0, padx=10, pady=5, sticky='w')
        self.item_var = tk.StringVar()
        self.item_menu = ttk.OptionMenu(frame, self.item_var, "")
        self.item_menu.grid(row=1, column=1, padx=10, pady=5)

        self.image_label = tk.Label(self.root, bg="#FFF8F0", text="Product Image", font=("Arial", 10))
        self.image_label.pack(pady=10)

        tk.Button(self.root, text="🛒 Add to Cart", command=self.add_to_cart, bg="#FFA07A", font=("Arial", 12)).pack(pady=10)

        self.cart_label = tk.Label(self.root, text="Cart: 0 items | ₹0", font=("Arial", 12), bg="#FFF8F0", fg="#000")
        self.cart_label.pack(pady=5)

        tk.Label(self.root, text="Delivery Method:", font=("Arial", 12), bg="#FFF8F0").pack()
        self.delivery_var = tk.StringVar(value="Pick-up")
        tk.Radiobutton(self.root, text="Home Delivery", variable=self.delivery_var, value="Home Delivery", bg="#FFF8F0", command=self.toggle_address).pack()
        tk.Radiobutton(self.root, text="Pick-up", variable=self.delivery_var, value="Pick-up", bg="#FFF8F0", command=self.toggle_address).pack()

        tk.Button(self.root, text="💳 Scan & Pay", command=self.show_qr_code, bg="#00CED1", font=("Arial", 12)).pack(pady=10)

        self.address_label = tk.Label(self.root, text="Enter your address:", font=("Arial", 11), bg="#FFF8F0")
        self.address_entry = tk.Entry(self.root, width=50)

        tk.Button(self.root, text="Place Order", command=self.place_order, bg="#32CD32", fg="white", font=("Arial", 12, "bold")).pack(pady=15)

        tk.Button(self.root, text="📷 Visit Instagram", command=self.open_instagram, bg="#E1306C", fg="white", font=("Arial", 10, "bold")).pack(pady=5)
        tk.Button(self.root, text="📧 Contact via Email", command=self.send_email, bg="#4682B4", fg="white", font=("Arial", 10)).pack(pady=5)
        tk.Label(self.root, text="📞 Call us at: +91 80543 08592", font=("Arial", 10, "bold"), bg="#FFF8F0", fg="#555").pack(pady=3)

    def show_qr_code(self):
        qr_path = os.path.join("images", "qr_code.jpg")
        try:
            qr_win = tk.Toplevel(self.root)
            qr_win.title("Scan & Pay")

            if not os.path.exists(qr_path):
                raise FileNotFoundError(f"QR Code not found at: {qr_path}")

            img = Image.open(qr_path)
            img = img.resize((250, 250))
            photo = ImageTk.PhotoImage(img)

            lbl = tk.Label(qr_win, image=photo)
            lbl.image = photo
            lbl.pack()

        except Exception as e:
            messagebox.showerror("QR Code", f"QR Code not found.\nExpected at: {qr_path}\n\n{e}")

    def open_instagram(self):
        webbrowser.open("https://www.instagram.com/roselyn_bakeryy?igsh=bWlrMnR5cTg0OWxt")

    def send_email(self):
        webbrowser.open("mailto:roselynbakerybytaran@gmail.com")

    def display_image(self, product_name):
        try:
            image_path = f"images/{product_name}.jpg"
            if not os.path.exists(image_path):
                raise FileNotFoundError
            img = Image.open(image_path)
            img = img.resize((200, 200))
            photo = ImageTk.PhotoImage(img)
            self.image_label.config(image=photo, text="")
            self.image_label.image = photo
        except:
            self.image_label.config(image='', text="No Image Available", font=("Arial", 10, "italic"))

    def update_items(self, selected_category):
        items = self.menu[selected_category]
        self.item_var.set("")
        self.item_menu['menu'].delete(0, 'end')
        for product in items:
            item_label = f"{product.name} - ₹{product.price}"
            self.item_menu['menu'].add_command(
                label=item_label,
                command=lambda value=item_label, product_name=product.name: [
                    self.item_var.set(value),
                    self.display_image(product_name)
                ]
            )
        if items:
            first_item_label = f"{items[0].name} - ₹{items[0].price}"
            self.item_var.set(first_item_label)
            self.display_image(items[0].name)

    def add_to_cart(self):
        item_text = self.item_var.get()
        if not item_text:
            messagebox.showwarning("No Selection", "Please select an item to add to cart.")
            return
        name, price = item_text.rsplit(" - ₹", 1)
        for item in self.menu[self.category_var.get()]:
            if item.name == name:
                self.cart.append(item)
                self.total += item.price_value
                break
        self.cart_label.config(text=f"Cart: {len(self.cart)} items | ₹{self.total}")
        messagebox.showinfo("Added to Cart", f"{name} added to cart!")

    def toggle_address(self):
        if self.delivery_var.get() == "Home Delivery":
            self.address_label.pack()
            self.address_entry.pack()
        else:
            self.address_label.pack_forget()
            self.address_entry.pack_forget()

    def place_order(self):
        if not self.cart:
            messagebox.showerror("Empty Cart", "Your cart is empty. Please add items.")
            return

        summary = "\n".join([f"- {item.name} - ₹{item.price}" for item in self.cart])
        summary += f"\n\nTotal: ₹{self.total}\nDelivery Method: {self.delivery_var.get()}"

        if self.delivery_var.get() == "Home Delivery":
            address = self.address_entry.get()
            if not address.strip():
                messagebox.showerror("Missing Address", "PLEASE ENTER A DELIVERY ADDRESS.")
                return
            summary += f"\nDelivery Address: {address}"
        else:
            summary += "\nPick-up at bakery."

        messagebox.showinfo("Order Summary", summary)

    def create_menu(self):
        return {
            "Half kg Cakes with customization": [
                Product("Chocolate Truffle Cake", 400,1000),
                Product("Vanilla Cream Cake", 350,400),
                Product("Red Velvet Cake", 400,500),
                Product("Black forest Cake", 300,500),
                Product("Semi Fondant Cake", 400,1000),
                Product("Mix fruit Cake", 350,500),
                Product("Rasmalai Cake", 500,800),
                Product("Rasgulla Cake", 450,700),
                Product("Ferrero rocher Cake", 550,800),
                Product("Gulab jamun Cake", 450,500),
                Product("Butterscotch Cake", 350,500),
                Product("Strawberry Cake", 300,500),
                Product("Mango Cake", 480,800),
                Product("Caramel cake", 450,700),
                Product("Chocolate cake", 350,800)
            ],
            "Half kg Cakes with no customization": [
                Product("Chocolate Truffle Cake", 500),
                Product("Vanilla Cream Cake", 250),
                Product("Red Velvet Cake", 300),
                Product("Black forest Cake", 250),
                Product("Semi Fondant Cake", 400),
                Product("Mix fruit Cake", 280),
                Product("Rasmalai Cake", 500),
                Product("Rasgulla Cake", 450),
                Product("Ferrero rocher Cake", 550),
                Product("Gulab jamun Cake", 450),
                Product("Butterscotch Cake", 350),
                Product("Strawberry Cake", 250),
                Product("Mango Cake", 480),
                Product("Blueberry Cake", 400),
                Product("Chocolate cake", 290)
            ],
             "One kg Cakes": [
                Product("Chocolate Truffle Cake", 900),
                Product("Vanilla Cream Cake", 650),
                Product("Red Velvet Cake", 800),
                Product("Black forest Cake", 850),
                Product("Semi Fondant Cake", 1000),
                Product("Mix fruit Cake", 650),
                Product("Rasmalai Cake", 800),
                Product("Rasgulla Cake", 750),
                Product("Ferrero rocher Cake", 950),
                Product("Gulab jamun Cake", 750),
                Product("Butterscotch Cake", 660),
                Product("Strawberry Cake", 550),
                Product("Blueberry Cake", 600),
                Product("Mango Cake", 690),
                Product("Chocolate Cake", 700),
                Product("Nutella Cake", 700),
                Product("Oreo Cake", 700),
                Product("Caramel Cake", 750),
                Product("Lotus biscoff cream Cake", 1300),
                Product("Butterscotch Cake", 700)
             ],
            "One piece Pastry": [
                Product("Chocolate Pastry", 25),
                Product("Truffle Pastry", 40),
                Product("Blueberry Pastry", 30),
                Product("Strawberry Pastry", 25),
                Product("Red valvet Pastry", 30),
                Product("Pineapple Pastry", 25)
            ],
            "Two Cupcake Box": [
                Product("Choco Chip Cupcake", 80),
                Product("Blueberry Cupcake", 80),
                Product("Strawberry Cupcake", 80),
                Product("Semi fondant Cupcake", 100),
                Product("Oreo Cupcake", 90),
                Product("Chocolate Truffle Cupcake", 130)
            ],
            "Four Cupcake Box": [
                Product("Choco Chip Cupcake", 150),
                Product("Blueberry Cupcake", 150),
                Product("Strawberry Cupcake", 150),
                Product("Semi fondant Cupcake", 180),
                Product("Oreo Cupcake", 160),
                Product("Chocolate Truffle Cupcake", 230)
            ],
            "Jar Cakes": [
                Product("Vanilla Jar Cake", 90),
                Product("Nutella Jar Cake", 100),
                Product("Oreo Jar Cake", 100),
                Product("Chocolate Jar Cake", 100),
                Product("Strawberry Jar Cake", 100),
                Product("Blueberry Jar Cake", 130),
                Product("Red valvet Jar Cake", 130),
                Product("Pineapple Jar Cake", 99),
                Product("Rasmalai Jar Cake", 150),
                Product("Lotus Biscoff Jar Cake", 190),
                Product("Mango Jar Cake", 170),
                Product("Truffle Jar Cake", 170)
            ],
            "Gift Hampers": [
                Product("Festive Sweet Hamper", 400,1000),
                Product("Mini Hampers", 500),
                Product("Snacks Hamper", 500,1000),
                Product("Snacks & chocolate Hamper", 400,1000),
                Product("Customized Hampers", 1000,5000),
                Product("Cake Hamper", 1000,5000)
            ],
            "Six piece Homemade Chocolates": [
                Product("Almond Chocolates bites", 100),
                Product("Dark Chocolate Bites", 110),
                Product("Milk Chocolate Bites", 115),
                Product("Truffle filling Chocolate Bites", 130),
                Product("Caramel filling Chocolate Bites", 130),
                Product("Dry fruit Chocolate Bites", 99),
                Product("Sprinkles decorated Chocolate Bites", 80),
                Product("Cake pop Chocolate five piece Bites", 120),
                Product("assorted chocolate", 150),
                Product("Bounty bars five piece", 140),
                Product("Cake Lolipop five piece", 125)
            ],
            "Homemade Chocolate Bar": [
                Product("Almond Chocolate bar", 100),
                Product("Dark Chocolate bar", 130),
                Product("Milk Chocolate bar", 140),
                Product("customized Chocolate bar", 150),
                Product("Dry fruit Chocolate bar", 130),
                Product("Assorted Chocolate box", 130),
                Product("Oreo Chocolate bar", 100),
                Product("Sprinkles decorated Chocolate Bars", 120)
            ],
            "Bento cakes": [
                Product("All customize cakes", 300),
                Product("simple cake", 250)
            ],
            "Cake shorts": [
                Product("Red velvet cakeshort", 40),
                Product("Mix fruit cakeshort", 40),
                Product("Pineapple cakeshort", 40),
                Product("Mango cakeshort", 40),
                Product("Chocolate cakeshort", 40),
                Product("Blueberry cakeshort", 50),
                Product("Strawberry cakeshort", 40),
                Product("Lotus biscoff cakeshort", 80),
                Product("Oreo cakeshort", 60),
                Product("Ferrero rocher cakeshort", 80)
            ],
            "Mini cake Box": [
                Product("red velvet", 70),
                Product("mix fruit", 60),
                Product("Pineapple", 60),
                Product("Mango", 70),
                Product("Chocolate", 70),
                Product("Blueberry", 80),
                Product("Strawberry", 60),
                Product("Gulab jamun", 78),
                Product("Rasmalai", 80),
                Product("Nutella", 85)
            ],
            "Tea cakes": [
                Product("Dryfruit tea cake", 300),
                Product("Tutti Frutti cake", 250),
                Product("Chocochip teacake", 300),
                Product("Coffee chocolate cake", 390),
                Product("Chocolate almond cake", 450),
                Product("Vanilla almond cake", 350),
                Product("Blueberry filling tea cake", 400),
                Product("whole wheat jaggery cake", 350),
                Product("Marble cake", 250),
                Product("whole wheat coffee walnut cake", 350)
            ],
            "Mawa cakes": [
                Product("Mawa Dryfruit cake", 300),
                Product("Mawa cake", 250),
                Product("Rabri Mawa cake", 300)
            ],
            "Brownies": [
                Product("classic Brownie", 300),
                Product("Walnut Almond Brownie", 400),
                Product("Fudgy Brownie", 350),
                Product("Belgium triple chocolate brownie", 750)
            ],
            "Four piece Muffins": [
                Product("Dryfruit muffins", 110),
                Product("chocolate muffins", 120),
                Product("Banana walnut muffins", 140),
                Product("Vanilla muffins", 100),
                Product("Chocochip muffins", 130),
                Product("Double chocolate muffins", 150),
                Product("Blueberry muffins", 170)
            ],
            "Tres leches cake": [
                Product("Classic milk cake", 100),
                Product("Mango Tres leches cake", 130),
                Product("Rasmalai Tres leches cake", 130),
                Product("Rose Tres leches cake", 125),
                Product("Pista Tres leches cake", 120)
            ],
            "Other items": [
                Product("Dream cake", 500,),
                Product("Glass cake", 50),
                Product("Four piece Burger Buns", 140),
                Product("Single Donuts", 80),
                Product("Taco cake", 90),
                Product("customize Bouquet", 100),
                Product("Classic Bread", 100),
                Product("Cheesecakes", 500,2500),
                Product("Single piece Choco Lawa cake", 50)
            ],
        }

if __name__ == "__main__":
    root = tk.Tk()
    app = BakeryApp(root)
    root.mainloop()





 