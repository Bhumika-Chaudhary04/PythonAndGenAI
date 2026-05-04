# Problem 8: Convert CSV-like string values to integers and calculate mean and maximum.

csv_values = "23,45,67,12"
numbers = [int(value) for value in csv_values.split(",")]

mean_value = sum(numbers) / len(numbers)
maximum_value = max(numbers)

print("Numbers:", numbers)
print("Mean:", mean_value)
print("Maximum:", maximum_value)
