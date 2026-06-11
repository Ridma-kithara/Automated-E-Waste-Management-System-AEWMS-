"""
Green Lantern Corps Recyclers
Automated E-Waste Management System (AEWMS)

Fundamentals of Programming Assignment
"""

from datetime import datetime
import json
import random

# -----------------------------------
# GLOBAL VARIABLES

waste_items = []
STORAGE_LIMIT = 1000


# -----------------------------------
# FILE HANDLING

def save_data():
    """Save data into JSON file."""

    try:
        with open("ewaste_data.json", "w") as file:
            json.dump(waste_items, file, indent=4)

        print("Data saved successfully!")

    except Exception as error:
        print("Error while saving data:", error)


def load_data():
    """Load data from JSON file."""

    global waste_items

    try:
        with open("ewaste_data.json", "r") as file:
            waste_items = json.load(file)

    except FileNotFoundError:
        waste_items = []

    except json.JSONDecodeError:
        print("JSON file is corrupted!")

    except Exception as error:
        print("Unexpected error:", error)


# -----------------------------------
# MENU

def display_menu():
    """Display main menu."""

    print("\n" + "=" * 60)
    print(" GREEN LANTERN CORPS RECYCLERS - AEWMS ")
    print("=" * 60)

    print("1. Add E-Waste Item")
    print("2. Display All Items")
    print("3. Update Item")
    print("4. Delete Item")
    print("5. Mark Item as Recycled")
    print("6. Search Item")
    print("7. Sort Items")
    print("8. Calculate Recycling Fee")
    print("9. Storage Status")
    print("10. Hazard Alerts")
    print("11. Generate Report")
    print("12. Exit")

    print("=" * 60)



# -----------------------------------
# Auto ID Generator

def generate_item_id():
    while True:
        random_number = random.randint(1000, 9999)
        item_id = f"WST{random_number}"

        exists = False

        for item in waste_items:
            if item["id"] == item_id:
                exists = True
                break

        if not exists:
            return item_id

# -----------------------------------
# ADD ITEM

def add_item():
    """Add new item."""

    try:
        print("\n--- ADD NEW ITEM ---")

        # Auto generated ID
        item_id = generate_item_id()

        print(f"Generated Item ID: {item_id}")

        device_name = input("Enter Device Name: ").strip()

        print("\nCategories")
        print("1. Recyclable")
        print("2. Hazardous")
        print("3. Non-Recyclable")

        category_choice = input("Select category: ")

        if category_choice == "1":
            category = "Recyclable"

        elif category_choice == "2":
            category = "Hazardous"

        elif category_choice == "3":
            category = "Non-Recyclable"

        else:
            raise ValueError("Invalid category selected!")

        weight = float(input("Enter weight (kg): "))

        if weight <= 0:
            raise ValueError("Weight must be positive!")

        fee_per_kg = float(
            input("Enter recycling fee per kg: ")
        )

        if fee_per_kg < 0:
            raise ValueError("Fee cannot be negative!")

        # Storage checking
        current_storage = calculate_total_storage()

        if current_storage + weight > STORAGE_LIMIT:
            raise Exception("Storage is full!")

        item = {
            "id": item_id,
            "device_name": device_name,
            "category": category,
            "weight": weight,
            "fee_per_kg": fee_per_kg,
            "status": "Stored",
            "date_added": str(datetime.now().date())
        }

        waste_items.append(item)

        print("Item added successfully!")

    except ValueError as value_error:
        print("Value Error:", value_error)

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# DISPLAY ITEMS

def display_items():
    """Display all items."""

    try:
        if len(waste_items) == 0:
            raise Exception("No records available!")

        print("\n--- E-WASTE ITEMS ---")

        for item in waste_items:

            print("-" * 50)

            print("Item ID       :", item["id"])
            print("Device Name   :", item["device_name"])
            print("Category      :", item["category"])
            print("Weight        :", item["weight"], "kg")
            print("Fee per kg    :", item["fee_per_kg"])
            print("Status        :", item["status"])
            print("Date Added    :", item["date_added"])

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# UPDATE ITEM

def update_item():
    """Update item weight."""

    try:
        item_id = input("Enter Item ID: ")

        found = False

        for item in waste_items:

            if item["id"] == item_id:

                new_weight = float(
                    input("Enter new weight: ")
                )

                if new_weight <= 0:
                    raise ValueError(
                        "Weight must be positive!"
                    )

                item["weight"] = new_weight

                print("Item updated successfully!")

                found = True

        if not found:
            raise Exception("Item not found!")

    except ValueError as value_error:
        print("Value Error:", value_error)

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# DELETE ITEM

def delete_item():
    """Delete waste item."""

    try:
        item_id = input("Enter Item ID to delete: ")

        for item in waste_items:

            if item["id"] == item_id:
                waste_items.remove(item)

                print("Item deleted successfully!")
                return

        raise Exception("Item not found!")

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# MARK AS RECYCLED

def mark_recycled():
    """Mark waste item as recycled."""

    try:
        item_id = input("Enter Item ID: ")

        for item in waste_items:

            if item["id"] == item_id:

                item["status"] = "Recycled"

                print("Item marked as recycled!")
                return

        raise Exception("Item not found!")

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# SEARCH ITEM

def search_item():
    """Search items."""

    try:
        print("\n1. Search by ID")
        print("2. Search by Device Name")

        choice = input("Enter choice: ")

        if choice == "1":

            item_id = input("Enter Item ID: ")

            for item in waste_items:

                if item["id"] == item_id:
                    print(item)
                    return

            raise Exception("Item not found!")

        elif choice == "2":

            device_name = input(
                "Enter Device Name: "
            ).lower()

            found = False

            for item in waste_items:

                if (
                    item["device_name"].lower()
                    == device_name
                ):

                    print(item)

                    found = True

            if not found:
                raise Exception("Item not found!")

        else:
            raise ValueError("Invalid menu choice!")

    except ValueError as value_error:
        print("Value Error:", value_error)

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# SORT ITEMS

def sort_items():
    """Sort items."""

    try:
        print("\n1. Sort by Weight")
        print("2. Sort by Category")

        choice = input("Enter choice: ")

        if choice == "1":

            sorted_items = sorted(
                waste_items,
                key=lambda x: x["weight"],
                reverse=True
            )

            print("\n--- SORTED BY WEIGHT ---")

            for item in sorted_items:
                print(
                    item["device_name"],
                    "-",
                    item["weight"],
                    "kg"
                )

        elif choice == "2":

            sorted_items = sorted(
                waste_items,
                key=lambda x: x["category"]
            )

            print("\n--- SORTED BY CATEGORY ---")

            for item in sorted_items:
                print(
                    item["device_name"],
                    "-",
                    item["category"]
                )

        else:
            raise ValueError("Invalid sorting option!")

    except ValueError as value_error:
        print("Value Error:", value_error)

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# CALCULATE FEES

def calculate_fee():
    """Calculate recycling fee."""

    try:

        selected_items = []

        while True:

            item_id = input("\nEnter Item ID: ")

            found = False

            for item in waste_items:

                if item["id"] == item_id:

                    selected_items.append(item)

                    found = True
                    print("Item Added Successfully!")
                    break

            if not found:
                print("Error: Item not found!")

            choice = input(
                "\nDo you want to add another item? (Y/N): "
            ).lower()

            if choice == "n":
                break

        # ---- CALCULATION PART ----

        grand_total = 0
        total_weight = 0

        print("\n======= FINAL BILL =======")

        for item in selected_items:

            total_fee = item["weight"] * item["fee_per_kg"]

            grand_total += total_fee
            total_weight += item["weight"]

            print("\n--- ITEM ---")
            print("Device Name :", item["device_name"])
            print("Weight      :", item["weight"], "kg")
            print("Fee per kg  :", item["fee_per_kg"])
            print("Total Fee   :", total_fee)

        # Discount based on TOTAL weight
        discount = 0

        if total_weight > 50:
            discount = grand_total * 0.05

        final_amount = grand_total - discount

        print("\n====================")
        print("Total Weight :", total_weight, "kg")
        print("Total Fee    :", grand_total)
        print("Discount     :", discount)
        print("Final Amount :", final_amount)
        print("====================")

    except Exception as error:
        print("Error:", error)

# -----------------------------------
# STORAGE STATUS

def calculate_total_storage():
    """Calculate total storage."""

    total = 0

    for item in waste_items:
        total += item["weight"]

    return total


def storage_status():
    """Check storage percentage."""

    try:
        total_storage = calculate_total_storage()

        percentage = (
            total_storage / STORAGE_LIMIT
        ) * 100

        print("\n--- STORAGE STATUS ---")

        print("Used Storage :", total_storage, "kg")
        print("Storage Limit:", STORAGE_LIMIT, "kg")

        print(
            "Storage Usage:",
            round(percentage, 2),
            "%"
        )

        if percentage >= 80:
            print("WARNING: Storage exceeds 80%!")

        if total_storage >= STORAGE_LIMIT:
            print("STORAGE FULL!")

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# HAZARD ALERT

def hazard_alert():
    """Check hazardous items."""

    try:
        found = False

        print("\n--- HAZARD ALERT ---")

        for item in waste_items:

            if item["category"] == "Hazardous":

                date_added = datetime.strptime(
                    item["date_added"],
                    "%Y-%m-%d"
                )

                days_stored = (
                    datetime.now() - date_added
                ).days

                if days_stored > 30:

                    print(
                        item["device_name"],
                        "stored for",
                        days_stored,
                        "days"
                    )

                    found = True

        if not found:
            raise Exception(
                "No hazardous alerts found!"
            )

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# GENERATE REPORT

def generate_report():
    """Generate report."""

    try:
        total_weight = 0
        total_fees = 0
        total_items = len(waste_items)

        for item in waste_items:

            total_weight += item["weight"]

            total_fees += (
                item["weight"] *
                item["fee_per_kg"]
            )

        report = f"""
========================================
 GREEN LANTERN AEWMS REPORT
========================================

Total Items Processed : {total_items}

Total Weight Collected: {total_weight} kg

Total Recycling Fees  : {total_fees}

========================================
"""

        print(report)

        with open("ewaste_report.txt", "w") as file:
            file.write(report)

        print("Report generated successfully!")

    except Exception as error:
        print("Error:", error)


# -----------------------------------
# MAIN PROGRAM

def main():
    """Main function."""

    load_data()

    while True:

        try:
            display_menu()

            choice = input("Enter your choice: ")

            if choice == "1":
                add_item()

            elif choice == "2":
                display_items()

            elif choice == "3":
                update_item()

            elif choice == "4":
                delete_item()

            elif choice == "5":
                mark_recycled()

            elif choice == "6":
                search_item()

            elif choice == "7":
                sort_items()

            elif choice == "8":
                calculate_fee()

            elif choice == "9":
                storage_status()

            elif choice == "10":
                hazard_alert()

            elif choice == "11":
                generate_report()

            elif choice == "12":

                save_data()

                print("Exiting program...")
                break

            else:
                raise ValueError(
                    "Invalid menu choice!"
                )

        except ValueError as value_error:
            print("Value Error:", value_error)

        except KeyboardInterrupt:
            print("\nProgram interrupted!")

        except Exception as error:
            print("Unexpected Error:", error)


# -----------------------------------
# RUN PROGRAM

main()