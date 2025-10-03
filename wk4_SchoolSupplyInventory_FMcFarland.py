#Felix McFarland
#CSC 120-01
#9/11/25
#wk4_SchoolSupply_Inventory
#Take inventory of school supplies


inventory = { "pencil":10, "notebook":5, "book bag":2 }
inventories = {}

def displays_inventory():
    print("--- Current Inventory ---")
    for item, quantity in inventory.items():
        print(item, quantity)
    print("-" * 20)

def add_item(item_name, quantity):
    inventory[item_name] = inventory.get(item_name, 0) + quantity;
    print("Added", quantity, "of", item_name, "to inventory.")

def remove_item(item_name, quantity):
    if item_name in inventory:
        if inventory[item_name] <= quantity:
            del inventory[item_name]
            print("Removed all", item_name, "from inventory.")
        else:
            inventory[item_name] -= quantity
        print("Removed", quantity, "of", item_name,". Remaining:" , inventory[item_name])
    else:
        print("Error:", item_name, " not found in inventory.")

#******Main Program Below*******
displays_inventory()

add_item("pens", 10)
add_item("hand sanitizer", 5)

displays_inventory()

remove_item("pencil", 1)

displays_inventory()

