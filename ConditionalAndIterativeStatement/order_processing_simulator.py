order_statuses = ["Pending", "Processing", "Delivered", "Failed", "Pending"]

for status in order_statuses:
    if status == "Failed":
        print("Processing stopped due to Failed status.")
        break

    print(f"Processing order: {status}")
