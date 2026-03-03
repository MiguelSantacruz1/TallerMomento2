import tkinter as tk
from tkinter import messagebox

class DistributionCenterApp:
    def __init__(self, master):
        self.master = master
        master.title("MiguelSantacruz1 - Distribution Center Simulator")
        master.geometry("750x500")
        master.config(bg="#e6f2ff")

        # DATA 
        self.queue_orders = []       
        self.truck_stack = []        
        self.shelves = [[], [], [], []]  
        self.categories = ["Balls", "Shoes", "Bags", "Uniforms", "Drugs"]

        self.create_ui()

    # QUEUE 
    def add_order(self):
        order = self.entry_order.get()
        category = self.var_category.get()
        if order and category:
            self.queue_orders.append((order, category))
            self.update_queue_display()
            self.entry_order.delete(0, tk.END)
        else:
            messagebox.showwarning("Error", "Enter an order and select a category")

    def process_order(self):
        if self.queue_orders:
            order, category = self.queue_orders.pop(0)
            aisle = hash(order) % 4
            self.shelves[aisle].append((order, category))
            self.update_queue_display()
            messagebox.showinfo("Processed", f"{order} ({category}) stored in aisle {aisle}")
        else:
            messagebox.showwarning("Empty Queue", "There are no pending orders")

    def update_queue_display(self):
        self.listbox_queue.delete(0, tk.END)
        for order, category in self.queue_orders:
            self.listbox_queue.insert(tk.END, f"{order} ({category})")

    # INVENTORY 
    def update_inventory(self):
        self.listbox_inventory.delete(0, tk.END)
        for i, aisle in enumerate(self.shelves):
            self.listbox_inventory.insert(tk.END, f"Aisle {i}: {aisle}")

    # TRUCK STACK 
    def load_truck(self):
        product = self.entry_truck.get()
        if product:
            self.truck_stack.append(product)
            self.update_truck_display()
            self.entry_truck.delete(0, tk.END)
        else:
            messagebox.showwarning("Error", "Enter a product")

    def unload_truck(self):
        if self.truck_stack:
            product = self.truck_stack.pop()  # LIFO
            self.update_truck_display()
            messagebox.showinfo("Delivered", f"Delivered product: {product}")
        else:
            messagebox.showwarning("Empty Truck", "The truck is empty")

    def update_truck_display(self):
        self.listbox_truck.delete(0, tk.END)
        for item in reversed(self.truck_stack):
            self.listbox_truck.insert(tk.END, item)

    #  UI  
    def create_ui(self):
        title = tk.Label(
            self.master,
            text="Distribution Center Simulator",
            font=("Arial", 16, "bold"),
            bg="#cce0ff",
            fg="#003366"
        )
        title.pack(pady=10, fill=tk.X)

        # Queue Frame
        frame_queue = tk.LabelFrame(self.master, text="Order Management", padx=10, pady=10,
                                    bg="#cce0ff", fg="#003366", font=("Arial", 12, "bold"))
        frame_queue.place(x=20, y=60, width=300, height=380)

        tk.Label(frame_queue, text="New Order:", bg="#cce0ff", fg="#003366").pack()
        self.entry_order = tk.Entry(frame_queue, width=25)
        self.entry_order.pack(pady=5)

        tk.Label(frame_queue, text="Category:", bg="#cce0ff", fg="#003366").pack(pady=(10,0))
        self.var_category = tk.StringVar()
        self.var_category.set(self.categories[0])
        menu_category = tk.OptionMenu(frame_queue, self.var_category, *self.categories)
        menu_category.config(width=20)
        menu_category.pack(pady=5)

        tk.Button(frame_queue, text="Add Order", width=20, bg="#6699ff", fg="white",
                  command=self.add_order).pack(pady=5)
        tk.Button(frame_queue, text="Process Order", width=20, bg="#3366cc", fg="white",
                  command=self.process_order).pack(pady=5)

        tk.Label(frame_queue, text="Current Queue:", bg="#cce0ff", fg="#003366").pack(pady=5)
        self.listbox_queue = tk.Listbox(frame_queue, width=30, height=10, bg="#e6f2ff")
        self.listbox_queue.pack()

        # Inventory Frame
        frame_inventory = tk.LabelFrame(self.master, text="Inventory", padx=10, pady=10,
                                        bg="#cce0ff", fg="#003366", font=("Arial", 12, "bold"))
        frame_inventory.place(x=340, y=60, width=380, height=180)

        tk.Button(frame_inventory, text="Update Inventory", bg="#6699ff", fg="white",
                  command=self.update_inventory).pack(pady=5)
        self.listbox_inventory = tk.Listbox(frame_inventory, width=50, height=6, bg="#e6f2ff")
        self.listbox_inventory.pack()

        # Truck Frame
        frame_truck = tk.LabelFrame(self.master, text="Truck Management (LIFO)", padx=10, pady=10,
                                    bg="#cce0ff", fg="#003366", font=("Arial", 12, "bold"))
        frame_truck.place(x=340, y=260, width=380, height=180)

        tk.Label(frame_truck, text="Product:", bg="#cce0ff", fg="#003366").pack()
        self.entry_truck = tk.Entry(frame_truck, width=25)
        self.entry_truck.pack(pady=5)

        tk.Button(frame_truck, text="Load Truck", bg="#6699ff", fg="white", width=20,
                  command=self.load_truck).pack(pady=5)
        tk.Button(frame_truck, text="Unload Truck", bg="#3366cc", fg="white", width=20,
                  command=self.unload_truck).pack(pady=5)

        self.listbox_truck = tk.Listbox(frame_truck, width=40, height=5, bg="#e6f2ff")
        self.listbox_truck.pack(pady=5)

root = tk.Tk()
app = DistributionCenterApp(root)
root.mainloop()