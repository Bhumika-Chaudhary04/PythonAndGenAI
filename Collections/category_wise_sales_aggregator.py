def aggregate_sales_by_category(sales_records):
    category_totals = {}

    for category, amount in sales_records:
        category_totals[category] = category_totals.get(category, 0) + amount

    return category_totals


if __name__ == "__main__":
    sales = [("Electronics", 1000), ("Furniture", 2000), ("Electronics", 1500)]
    print(aggregate_sales_by_category(sales))
