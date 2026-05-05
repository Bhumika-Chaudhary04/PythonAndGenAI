def merge_inventories(inventory_a, inventory_b):
    """Merge dictionaries and sum values for duplicate keys."""
    all_items = list(inventory_a.keys()) + [
        item for item in inventory_b.keys() if item not in inventory_a
    ]

    return {
        item: inventory_a.get(item, 0) + inventory_b.get(item, 0)
        for item in all_items
    }


if __name__ == "__main__":
    inventory_a = {"A": 5, "B": 10}
    inventory_b = {"A": 3, "C": 8}

    print(merge_inventories(inventory_a, inventory_b))
