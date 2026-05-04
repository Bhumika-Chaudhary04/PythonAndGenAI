def normalize_product_ids(product_ids):
    normalized = []

    for product_id in product_ids:
        clean_id = product_id.upper().replace("_", "-")
        normalized.append(clean_id)

    return normalized


if __name__ == "__main__":
    print(normalize_product_ids(["prod-001", "PROD_002", "prod-003"]))
