import random
import csv
import os

def generate_complex_csv(filename):
    categories = ["Product Sales", "Service Income", "Consulting", "Subscription"]
    expense_types = ["Salaries", "Marketing", "Rent", "Utilities", "Supplies"]
    regions = ["North", "South", "East", "West"]
    channels = ["Online", "Retail", "Wholesale"]

    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            "Month", "Region", "Channel", "Category", "Units Sold", "Unit Price ($)",
            "Revenue ($)", "Expense Type", "Fixed Cost ($)", "Variable Cost ($)", "Expenses ($)"
        ])

        for month in range(1, 13):
            for _ in range(random.randint(2, 5)):  # Multiple entries per month
                region = random.choice(regions)
                channel = random.choice(channels)
                category = random.choice(categories)
                expense_type = random.choice(expense_types)
                units_sold = random.randint(50, 500)
                unit_price = random.uniform(20, 200)
                revenue = round(units_sold * unit_price, 2)
                fixed_cost = random.randint(1000, 5000)
                variable_cost = round(units_sold * random.uniform(5, 30), 2)
                expenses = round(fixed_cost + variable_cost, 2)

                writer.writerow([
                    f"Month {month}", region, channel, category, units_sold,
                    round(unit_price, 2), revenue, expense_type, fixed_cost,
                    variable_cost, expenses
                ])

if __name__ == "__main__":
    output_folder = "complex_csvs"
    os.makedirs(output_folder, exist_ok=True)

    for year in range(2000, 2025):
        generate_complex_csv(os.path.join(output_folder, f"sales_data_{year}.csv"))
