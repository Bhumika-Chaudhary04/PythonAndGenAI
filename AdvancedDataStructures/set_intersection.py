def common_order_items(order_list_a, order_list_b):
    """Find common items using set intersection."""
    return order_list_a.intersection(order_list_b)


if __name__ == "__main__":
    order_a = {"Laptop", "Mouse"}
    order_b = {"Mouse", "Keyboard"}

    print(common_order_items(order_a, order_b))
