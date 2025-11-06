import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

def calculate_business_finances_from_csv(file_path):
    print(f"\nProcessing file: {os.path.basename(file_path)}")
    print("Welcome to the Business Finance Calculator!")

    # Read the CSV file
    df = pd.read_csv(file_path)

    if 'Revenue ($)' not in df.columns or 'Expenses ($)' not in df.columns:
        print("CSV must contain 'Revenue ($)' and 'Expenses ($)' columns.")
        return

    # Calculate totals
    total_revenue = df['Revenue ($)'].sum()
    total_expenses = df['Expenses ($)'].sum()
    profit_or_loss = total_revenue - total_expenses

    # Display summary
    print("\n--- Yearly Business Summary ---")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Expenses: ${total_expenses:,.2f}")

    if profit_or_loss > 0:
        print(f"Profit: ${profit_or_loss:,.2f}")
    elif profit_or_loss < 0:
        print(f"Loss: ${-profit_or_loss:,.2f}")
    else:
        print("Break-even: No profit or loss.")

    # Monthly profit
    df["Profit ($)"] = df["Revenue ($)"] - df["Expenses ($)"]

    # Plot
    df["Profit ($)"] = df["Revenue ($)"] - df["Expenses ($)"]
    df_grouped = df.groupby("Month")[["Revenue ($)", "Expenses ($)", "Profit ($)"]].sum().reset_index()
    plt.figure(figsize=(10, 6))
    plt.plot(df_grouped["Month"], df_grouped["Revenue ($)"], marker='o', label="Revenue ($)")
    plt.plot(df_grouped["Month"], df_grouped["Expenses ($)"], marker='o', label="Expenses ($)")
    plt.plot(df_grouped["Month"], df_grouped["Profit ($)"], marker='o', label="Profit ($)")

    plt.title(f"Monthly Business Finances - {os.path.basename(file_path)}")
    plt.xlabel("Month")
    plt.ylabel("Amount ($)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

#Loop through all CSV files in the folder
folder_path = folder_path = r"C:\Users\386943\Downloads\oct17\complex_csvs"
csv_files = glob.glob(os.path.join(folder_path, "*.csv"))

for file in csv_files:
    calculate_business_finances_from_csv(file)