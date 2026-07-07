import sys


def parse_inventory() -> dict[str, int]:
    inventory = {}
    for i in range(1, len(sys.argv)):
        arg = sys.argv[i]
        if ':' not in arg:
            print(f"Error- invalid parameter '{arg}'")
            continue
        parts = arg.split(":")
        if len(parts) != 2:
            print(f"Error- invalid parameter '{arg}'")
            continue
        item = parts[0]
        quantity_str = parts[1]
        try:
            quantity = int(quantity_str)
        except ValueError as e:
            print(f"Quantity error for '{item}': {e}")
            continue
        if item not in inventory:
            inventory.update({item: quantity})
        else:
            print(f"Redundant item '{item}'- discarding")
    return inventory


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory()
    print(f"Got inventory: {inventory}")
    items = list(inventory.keys())
    print(f"Item list: {items}")
    total_quantity = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total_quantity}")
    for i in inventory:
        inv_count = inventory[i]
        item_percentage = round(inv_count / total_quantity * 100, 1)
        print(f"Item {i} represents {item_percentage}%")
    max_quantity = 0
    min_quantity = inventory[items[0]]
    max_item = ""
    min_item = items[0]
    for item in inventory:
        quantity = inventory[item]
        if quantity > max_quantity:
            max_quantity = quantity
            max_item = item
        if quantity < min_quantity:
            min_quantity = quantity
            min_item = item
    print(f"Item most abundant: {max_item} with quantity {max_quantity}")
    print(f"Item least abundant: {min_item} with quantity {min_quantity}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
