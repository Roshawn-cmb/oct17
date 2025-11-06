
import random

def generate_random_csv(filename):
    with open(filename, 'w') as f:
        f.write("Month,Revenue ($),Expenses ($)\n")
        for i in range(1, 13):
            revenue = random.randint(10000, 50000)  # Random revenue between $10,000 and $50,000
            expenses = random.randint(5000, 30000)   # Random expenses between $
        
            f.write(f"Month {i},{revenue},{expenses}\n")

if __name__ == "__main__":
    for i in range(2000, 2025):
        generate_random_csv(f"sales_data_{i}.csv")