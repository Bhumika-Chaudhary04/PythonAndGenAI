def format_coordinates(coordinates):
    x, y, z = coordinates
    return f"Coordinates: X={x}, Y={y}, Z={z}"


if __name__ == "__main__":
    print(format_coordinates((10, 20, 30)))
