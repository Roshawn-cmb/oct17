import pandas as pd
import matplotlib.pyplot as plt
#df stands for dataframe
def calculate_business_finances_from_csv(file_path):
    print("Welcome to the Business Finance Calculator!")

    # Read the CSV file
    df = pd.read_csv(file_path)

    if 'Revenue ($)' not in df.columns or 'Expenses ($)' not in df.columns:
        print("CSV must contain 'Revenue ($)' and 'Expenses ($)' columns.")
        return

    # Calculate total ammount of money they spent loss and made during this year 
    total_revenue = df['Revenue ($)'].sum()
    total_expenses = df['Expenses ($)'].sum()
    profit_or_loss = total_revenue - total_expenses

    # Display the ammount they spent and earned over the year
    print("\n--- Yearly Business Summary ---")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Expenses: ${total_expenses:,.2f}")

    if profit_or_loss > 0:
        print(f"Profit: ${profit_or_loss:,.2f}")
    elif profit_or_loss < 0:
        print(f"Loss: ${-profit_or_loss:,.2f}")
    else:
        print("Break-even: No profit or loss.")

    # Calculate monthly profit
    df["Profit ($)"] = df["Revenue ($)"] - df["Expenses ($)"]

    # Plot the data on a graph to show trends or the differences over time 
    plt.figure(figsize=(10, 6))
    plt.plot(df["Month"], df["Revenue ($)"], marker='o', label="Revenue")
    plt.plot(df["Month"], df["Expenses ($)"], marker='o', label="Expenses")
    plt.plot(df["Month"], df["Profit ($)"], marker='o', label="Profit")

    plt.title("Monthly Business Finances")
    plt.xlabel("Month")
    plt.ylabel("Amount ($)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

calculate_business_finances_from_csv("sales_data.csv")

