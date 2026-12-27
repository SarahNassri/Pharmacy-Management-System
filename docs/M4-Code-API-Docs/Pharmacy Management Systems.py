import json
import tkinter as tk
from tkinter import ttk


class PharmacyManagementSystem:
    """Manage medicine inventory records in memory and persist them in JSON.

    Attributes:
        medicines (dict): Dictionary mapping lowercase medicine names to dicts
            with ``cost``, ``quantity``, ``type``, and ``brand`` keys.
        data_file (str): File path to the JSON storage file.
    """

    def __init__(self, data_file):
        """Initialize the inventory manager and load data from disk.

        Args:
            data_file (str): Path to ``pharmacy_data.json``.
        """
        self.medicines = {}
        self.data_file = data_file
        self.load_data()

    def add_medicine(self, name, cost, quantity, med_type, brand):
        """Update an existing medicine entry if its key is already present.

        Args:
            name (str): Exact key in ``self.medicines``.
            cost (float): Unit cost of the medicine.
            quantity (int): Available stock quantity.
            med_type (str): Medicine dosage form or category.
            brand (str): Manufacturer or brand name.

        Raises:
            OSError: If ``save_data()`` fails to write the JSON file.
        """
        if name in self.medicines:
            self.medicines[name] = {
                "cost": cost,
                "quantity": quantity,
                "type": med_type,
                "brand": brand,
            }
            self.save_data()

    def delete_medicine(self, name):
        """Delete a medicine record from memory and persist the change.

        Args:
            name (str): Exact key of the medicine to remove.

        Raises:
            OSError: If ``save_data()`` fails to write the JSON file.
        """
        if name in self.medicines:
            del self.medicines[name]
            self.save_data()

    def edit_medicine(self, name, cost, quantity, med_type, brand):
        """Overwrite an existing medicine entry and save to JSON.

        Args:
            name (str): Exact key of the medicine to update.
            cost (float): Updated cost value.
            quantity (int): Updated quantity value.
            med_type (str): Updated type value.
            brand (str): Updated brand value.

        Raises:
            OSError: If ``save_data()`` fails to write the JSON file.
        """
        if name in self.medicines:
            self.medicines[name] = {
                "cost": cost,
                "quantity": quantity,
                "type": med_type,
                "brand": brand,
            }
            self.save_data()

    def get_inventory(self):
        """Return a formatted multi-line text summary of all medicines.

        Returns:
            str: Text starting with ``Inventory:`` followed by each record.

        Raises:
            KeyError: If any record in ``self.medicines`` lacks expected keys.
        """
        inventory = "Inventory:\n"
        for name, info in self.medicines.items():
            inventory += (
                f"Name: {name}, Cost: {info['cost']}, Quantity: {info['quantity']}, "
                f"Type: {info['type']}, Brand: {info['brand']}\n"
            )
        return inventory

    def load_data(self):
        """Load records from ``self.data_file`` into ``self.medicines``.

        Falls back to an empty dictionary if the file is missing or invalid JSON.
        """
        try:
            with open(self.data_file, "r") as file:
                self.medicines = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.medicines = {}

    def save_data(self):
        """Serialize ``self.medicines`` to ``self.data_file`` with indent 4.

        Raises:
            OSError: If the file cannot be opened or written.
        """
        with open(self.data_file, "w") as file:
            json.dump(self.medicines, file, indent=4)


class PharmacyManagementSystemGUI:
    """Tkinter desktop GUI for managing pharmacy inventory and sales.

    Attributes:
        root (tk.Tk): Main application window.
        data_file (str): Path to ``pharmacy_data.json``.
        bg_image (tk.PhotoImage): Background image loaded from ``background.png``.
        pharmacy_system (PharmacyManagementSystem): Backend inventory manager.
        search_entry (tk.Entry): Search input created inside ``display_inventory``.
        inventory_tree (ttk.Treeview): Inventory table created inside ``display_inventory``.
    """

    def __init__(self, root):
        """Initialize GUI state, data layer, and main menu controls.

        Args:
            root (tk.Tk): Root Tkinter window instance.

        Raises:
            tk.TclError: If ``background.png`` cannot be loaded.
        """
        self.root = root
        self.root.title("Pharmacy Management System")
        self.data_file = "pharmacy_data.json"
        self.bg_image = tk.PhotoImage(file="background.png")

        self.pharmacy_system = PharmacyManagementSystem(self.data_file)

        self.initialize_gui()

    def initialize_gui(self):
        """Build the main menu window, background label, and action buttons."""
        bg_label = tk.Label(self.root, image=self.bg_image)
        bg_label.place(relwidth=1, relheight=1)

        title_font = ("Arial", 24)
        label_bg_color = "#3498db"

        self.label = tk.Label(
            self.root,
            text="Pharmacy Management System Menu",
            font=title_font,
            bg=label_bg_color,
            fg="white",
        )
        self.label.pack(fill=tk.BOTH, padx=20, pady=10)

        button_font = ("Arial", 16)

        add_button = tk.Button(
            self.root, text="Add Medicine", command=self.add_medicine, font=button_font
        )
        add_button.pack(pady=(20))

        delete_button = tk.Button(
            self.root, text="Delete Medicine", command=self.delete_medicine, font=button_font
        )
        delete_button.pack(pady=20)

        edit_button = tk.Button(
            self.root, text="Edit Medicine", command=self.edit_medicine, font=button_font
        )
        edit_button.pack(pady=20)

        sale_button = tk.Button(
            self.root, text="Sell Medicine", command=self.sell_medicine, font=button_font
        )
        sale_button.pack(pady=20)

        display_button = tk.Button(
            self.root, text="Display Inventory", command=self.display_inventory, font=button_font
        )
        display_button.pack(pady=20)

        quit_button = tk.Button(
            self.root, text="Quit", command=self.root.quit, font=button_font
        )
        quit_button.pack(pady=20)

    def add_medicine(self):
        """Open a ``Toplevel`` form to add a new medicine record."""
        add_window = tk.Toplevel(self.root)
        add_window.title("Add Medicine")
        add_window.geometry("400x300")

        add_bg_label = tk.Label(add_window, image=self.bg_image)
        add_bg_label.place(relwidth=1, relheight=1)

        name_label = tk.Label(add_window, text="Medicine Name:")
        name_label.pack()
        name_entry = tk.Entry(add_window)
        name_entry.pack()

        cost_label = tk.Label(add_window, text="Cost:")
        cost_label.pack()
        cost_entry = tk.Entry(add_window)
        cost_entry.pack()

        quantity_label = tk.Label(add_window, text="Quantity:")
        quantity_label.pack()
        quantity_entry = tk.Entry(add_window)
        quantity_entry.pack()

        type_label = tk.Label(add_window, text="Type:")
        type_label.pack()
        type_entry = tk.Entry(add_window)
        type_entry.pack()

        brand_label = tk.Label(add_window, text="Brand:")
        brand_label.pack()
        brand_entry = tk.Entry(add_window)
        brand_entry.pack()

        add_button = tk.Button(
            add_window,
            text="Add",
            command=lambda: self.add_medicine_to_file(
                name_entry.get(),
                float(cost_entry.get()),
                int(quantity_entry.get()),
                type_entry.get(),
                brand_entry.get(),
            ),
        )
        add_button.pack()

        add_window.bind("<Return>", lambda event=None: add_button.invoke())

    def add_medicine_to_file(self, name, cost, quantity, med_type, brand):
        """Add a unique medicine entry (lowercased) and save to JSON.

        Args:
            name (str): Raw medicine name from the form.
            cost (float): Unit cost value.
            quantity (int): Initial stock quantity.
            med_type (str): Medicine type or category.
            brand (str): Brand name.

        Raises:
            OSError: If ``save_data()`` cannot write ``pharmacy_data.json``.
        """
        name = name.lower()
        if name not in self.pharmacy_system.medicines:
            self.pharmacy_system.medicines[name] = {
                "cost": cost,
                "quantity": quantity,
                "type": med_type,
                "brand": brand,
            }
            self.pharmacy_system.save_data()
            print(f"Medicine '{name}' added to inventory.")
        else:
            print(f"Error: Medicine '{name}' already exists in inventory.")

    def delete_medicine(self):
        """Open a ``Toplevel`` dialog to delete a medicine by name."""
        delete_window = tk.Toplevel(self.root)
        delete_window.title("Delete Medicine")
        delete_window.geometry("400x300")

        add_bg_label = tk.Label(delete_window, image=self.bg_image)
        add_bg_label.place(relwidth=1, relheight=1)

        name_label = tk.Label(delete_window, text="Medicine Name:")
        name_label.pack()
        name_entry = tk.Entry(delete_window)
        name_entry.pack()

        delete_button = tk.Button(
            delete_window,
            text="Delete",
            command=lambda: self.delete_medicine_from_file(name_entry.get().lower()),
        )
        delete_button.pack()

        delete_window.bind("<Return>", lambda event=None: delete_button.invoke())

    def delete_medicine_from_file(self, name):
        """Delete a matching medicine case-insensitively and save to JSON.

        Args:
            name (str): Lowercased medicine name to delete.

        Raises:
            OSError: If ``delete_medicine()`` fails during ``save_data()``.
        """
        name = name.lower()
        real_name = None
        for n in self.pharmacy_system.medicines:
            if n.lower() == name:
                real_name = n
                break
        if real_name:
            self.pharmacy_system.delete_medicine(real_name)
        else:
            print(f"Error: Medicine '{name}' not found in inventory")

    def edit_medicine(self):
        """Open a ``Toplevel`` form to edit an existing medicine record."""
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Medicine")
        edit_window.geometry("400x300")

        add_bg_label = tk.Label(edit_window, image=self.bg_image)
        add_bg_label.place(relwidth=1, relheight=1)

        name_label = tk.Label(edit_window, text="Medicine Name:")
        name_label.pack()
        name_entry = tk.Entry(edit_window)
        name_entry.pack()

        cost_label = tk.Label(edit_window, text="Cost:")
        cost_label.pack()
        cost_entry = tk.Entry(edit_window)
        cost_entry.pack()

        quantity_label = tk.Label(edit_window, text="Quantity:")
        quantity_label.pack()
        quantity_entry = tk.Entry(edit_window)
        quantity_entry.pack()

        type_label = tk.Label(edit_window, text="Type:")
        type_label.pack()
        type_entry = tk.Entry(edit_window)
        type_entry.pack()

        brand_label = tk.Label(edit_window, text="Brand:")
        brand_label.pack()
        brand_entry = tk.Entry(edit_window)
        brand_entry.pack()

        edit_button = tk.Button(
            edit_window,
            text="Edit",
            command=lambda: self.edit_medicine_in_file(
                name_entry.get(),
                float(cost_entry.get()),
                int(quantity_entry.get()),
                type_entry.get(),
                brand_entry.get(),
            ),
        )
        edit_button.pack()

        edit_window.bind("<Return>", lambda event=None: edit_button.invoke())

    def edit_medicine_in_file(self, name, med_type, brand, cost, quantity):
        """Update an existing medicine case-insensitively and save to JSON.

        Args:
            name (str): Medicine name to look up.
            med_type (str): Updated medicine type.
            brand (str): Updated brand name.
            cost (float): Updated cost value.
            quantity (int): Updated quantity value.

        Raises:
            OSError: If ``edit_medicine()`` fails during ``save_data()``.
        """
        name = name.lower()
        real_name = None
        for n in self.pharmacy_system.medicines:
            if n.lower() == name:
                real_name = n
                break
        if real_name:
            self.pharmacy_system.edit_medicine(real_name, med_type, brand, cost, quantity)
        else:
            print(f"Error: Medicine '{name}' not found in inventory")

    def sell_medicine(self):
        """Open a ``Toplevel`` dialog to sell a specified medicine quantity."""
        sell_window = tk.Toplevel(self.root)
        sell_window.title("Sell Medicine")
        sell_window.geometry("400x200")

        sell_bg_label = tk.Label(sell_window, image=self.bg_image)
        sell_bg_label.place(relwidth=1, relheight=1)

        name_label = tk.Label(sell_window, text="Medicine Name:")
        name_label.pack()
        name_entry = tk.Entry(sell_window)
        name_entry.pack()

        quantity_label = tk.Label(sell_window, text="Quantity Sold:")
        quantity_label.pack()
        quantity_entry = tk.Entry(sell_window)
        quantity_entry.pack()

        sell_button = tk.Button(
            sell_window,
            text="Sell",
            command=lambda: self.sell_medicine_from_inventory(
                name_entry.get().lower(), int(quantity_entry.get())
            ),
        )
        sell_button.pack()
        sell_window.bind("<Return>", lambda event=None: sell_button.invoke())

    def sell_medicine_from_inventory(self, name, quantity_sold):
        """Deduct sold stock if available and persist the updated inventory.

        Args:
            name (str): Lowercased medicine name to sell.
            quantity_sold (int): Number of units requested for sale.

        Raises:
            OSError: If ``save_data()`` fails to write ``pharmacy_data.json``.
        """
        name = name.lower()
        if name in (n.lower() for n in self.pharmacy_system.medicines):
            for real_name, info in self.pharmacy_system.medicines.items():
                if name.lower() == real_name.lower():
                    current_quantity = info["quantity"]
                    if current_quantity >= quantity_sold:
                        new_quantity = current_quantity - quantity_sold
                        self.pharmacy_system.medicines[real_name]["quantity"] = new_quantity
                        print(
                            f"{quantity_sold} units of {real_name} sold. "
                            f"Updated quantity: {new_quantity}"
                        )
                        self.pharmacy_system.save_data()
                        return
                    else:
                        print(f"Error: Not enough {real_name} in inventory")
                        return
        else:
            print(f"Error: Medicine '{name}' not found in inventory")

    def display_inventory(self):
        """Open the inventory window with search, sorting controls, and Treeview."""
        display_window = tk.Toplevel(self.root)
        display_window.title("Inventory")
        display_window.geometry("1000x800")

        self.search_entry = tk.Entry(display_window)
        self.search_entry.pack(pady=10)
        search_button = tk.Button(
            display_window, text="Search", command=self.search_inventory
        )
        search_button.pack()
        self.search_entry.bind("<Return>", lambda event=None: self.search_inventory())

        alpha_sort_button = tk.Button(
            display_window, text="Sort Alphabetically", command=self.sort_alphabetically
        )
        alpha_sort_button.pack(pady=10)

        last_added_sort_button = tk.Button(
            display_window, text="Sort by Last Added", command=self.sort_by_last_added
        )
        last_added_sort_button.pack(pady=10)

        self.inventory_tree = ttk.Treeview(
            display_window, columns=("S.No", "Name", "Type", "Brand", "Cost", "Quantity")
        )

        self.inventory_tree.heading("#1", text="S.No")
        self.inventory_tree.heading("#2", text="Name")
        self.inventory_tree.heading("#3", text="Type")
        self.inventory_tree.heading("#4", text="Brand")
        self.inventory_tree.heading("#5", text="Cost")
        self.inventory_tree.heading("#6", text="Quantity")

        style = ttk.Style()
        style.configure(
            "Treeview.Heading",
            background="skyblue",
            foreground="black",
            font=("Arial", 12, "bold"),
        )
        style.configure("Treeview", background="lightcyan", fieldbackground="lightcyan")

        self.inventory_tree.delete(*self.inventory_tree.get_children())

        for i, (name, info) in enumerate(self.pharmacy_system.medicines.items(), start=1):
            data = (i, name, info["type"], info["brand"], info["cost"], info["quantity"])
            self.inventory_tree.insert("", "end", values=data)

        self.inventory_tree.pack(expand=True, fill="both")
        separator = ttk.Separator(display_window, orient="horizontal")
        separator.pack(fill="x")

        self.inventory_tree.column("#1", width=10)
        self.inventory_tree.column("#2", width=200)
        self.inventory_tree.column("#3", width=50)
        self.inventory_tree.column("#4", width=150)
        self.inventory_tree.column("#5", width=50)
        self.inventory_tree.column("#6", width=50)
        self.inventory_tree.pack(expand=True, fill="both")
        self.inventory_tree.column("#0", width=0)
        separator = ttk.Separator(display_window, orient="horizontal")
        separator.pack(fill="x")

        self.display_inventory_with_data(self.pharmacy_system.medicines)

    def sort_alphabetically(self):
        """Sort medicine records alphabetically by name and refresh the table."""
        sorted_medicines = dict(
            sorted(self.pharmacy_system.medicines.items(), key=lambda item: item[0].lower())
        )
        self.display_inventory_with_data(sorted_medicines)

    def sort_by_last_added(self):
        """Display medicine records in their original insertion order."""
        self.display_inventory_with_data(self.pharmacy_system.medicines)

    def display_inventory_with_data(self, data):
        """Clear and populate ``self.inventory_tree`` from a medicine mapping.

        Args:
            data (dict): Mapping of medicine names to attribute dictionaries.
        """
        for item in self.inventory_tree.get_children():
            self.inventory_tree.delete(item)

        for i, (name, info) in enumerate(data.items(), start=1):
            capitalized_name = name.capitalize()
            row = (i, capitalized_name, info["type"], info["brand"], info["cost"], info["quantity"])
            self.inventory_tree.insert("", "end", values=row)

    def search_inventory(self):
        """Filter ``self.inventory_tree`` by ``self.search_entry`` or reload all."""
        search_text = self.search_entry.get().lower()
        if not search_text:
            self.display_inventory()
        else:
            for item in self.inventory_tree.get_children():
                self.inventory_tree.delete(item)
            for i, (name, info) in enumerate(self.pharmacy_system.medicines.items(), start=1):
                if search_text in name.lower():
                    data = (i, name, info["type"], info["brand"], info["cost"], info["quantity"])
                    self.inventory_tree.insert("", "end", values=data)

    def filter_inventory(self):
        """Populate ``self.inventory_tree`` with entries matching ``search_entry``.

        Note:
            Unlike ``search_inventory()``, an empty search query clears the table.
        """
        search_text = self.search_entry.get().lower()

        for item in self.inventory_tree.get_children():
            self.inventory_tree.delete(item)

        for i, (name, info) in enumerate(self.pharmacy_system.medicines.items(), start=1):
            if search_text in name.lower():
                data = (i, name, info["type"], info["brand"], info["cost"], info["quantity"])
                self.inventory_tree.insert("", "end", values=data)
                