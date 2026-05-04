def get_unique_regions(regions):
    return sorted(set(regions))


if __name__ == "__main__":
    regions = ["APAC", "EMEA", "AMER", "APAC"]
    print(get_unique_regions(regions))
