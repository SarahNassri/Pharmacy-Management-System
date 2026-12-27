# Module Interface Specification — Pharmacy Management System

> **Note:** Because the Pharmacy Management System is a local Python/Tkinter desktop application without an external REST API, `openapi.yaml` and Swagger UI are replaced by this Module Interface Specification per the M4 guidelines.

## 1. Internal Module Interfaces

| Module / Method | Inputs | Outputs / Side Effects | Possible Errors / Exceptions |
| :--- | :--- | :--- | :--- |
| `PharmacyManagementSystem(data_file)` | `data_file` (`str`) | Initializes `medicines` (`dict`) and runs `load_data()` | `FileNotFoundError`, `json.JSONDecodeError` (handled internally by resetting to `{}`) |
| `load_data()` | None | Loads JSON records from `self.data_file` into `self.medicines` | Handled internally; falls back to empty `{}` |
| `save_data()` | Uses `self.medicines` | Serializes `self.medicines` to `pharmacy_data.json` (`indent=4`) | `OSError` if file cannot be opened or written |
| `get_inventory()` | None | Returns formatted multi-line inventory string | `KeyError` if a stored medicine entry is missing expected keys |
| `add_medicine_to_file(name, cost, quantity, med_type, brand)` | `str, float, int, str, str` | Stores lowercased medicine record and calls `save_data()`, or prints duplicate error | Duplicate medicine message, `ValueError` on invalid numeric GUI input, `OSError` |
| `delete_medicine_from_file(name)` | `str` | Removes matching record (case-insensitive) via `delete_medicine()` and saves | Not-found message printed to console, `OSError` |
| `edit_medicine_in_file(name, med_type, brand, cost, quantity)` | `str, str, str, float, int` | Updates matching record via `edit_medicine()` and saves | Not-found message printed to console, `ValueError` on GUI input, `OSError` |
| `sell_medicine_from_inventory(name, quantity_sold)` | `str, int` | Deducts `quantity_sold` when stock is sufficient and calls `save_data()` | Insufficient stock or not-found message printed to console, `ValueError` on GUI input, `OSError` |
| `display_inventory()` / `search_inventory()` / `sort_alphabetically()` | Optional query from `search_entry` | Populates or filters `ttk.Treeview` columns (`S.No`, `Name`, `Type`, `Brand`, `Cost`, `Quantity`) | `AttributeError` if called before `display_inventory()` initializes widgets |

## 2. Sample Request / Response Equivalents

### Successful Sale (`sell_medicine_from_inventory("panadol", 2)`)
* **Pre-state:** `{"panadol": {"cost": 3.5, "quantity": 10, "type": "tablet", "brand": "GSK"}}`
* **Result:** Console prints `2 units of panadol sold. Updated quantity: 8` and `pharmacy_data.json` updates `"quantity"` to `8`.

### Failed Sale — Insufficient Stock (`sell_medicine_from_inventory("panadol", 50)`)
* **Result:** Console prints `Error: Not enough panadol in inventory` and `save_data()` is not called.
