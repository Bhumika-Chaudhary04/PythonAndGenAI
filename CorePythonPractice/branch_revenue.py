# Problem 7: Find the branch with the highest total revenue.

branch_revenue = {
    "Mumbai": [120000, 135000, 150000],
    "Delhi": [110000, 145000, 155000],
    "Bangalore": [160000, 150000, 170000],
}

highest_branch = ""
highest_revenue = 0

for branch, revenues in branch_revenue.items():
    total_revenue = sum(revenues)
    print(branch, "total revenue:", total_revenue)

    if total_revenue > highest_revenue:
        highest_revenue = total_revenue
        highest_branch = branch

print("Branch with highest total revenue:", highest_branch)
print("Highest total revenue:", highest_revenue)
