import pandas as pd
import matplotlib.pyplot as plt

TAX_RATE = 0.198  # 19.8%

def calculate_business_finances_from_csv(file_path):
    print("Welcome to the Business Finance Calculator!")

    # Read the CSV file
    df = pd.read_csv(file_path)

    if 'Revenue ($)' not in df.columns or 'Expenses ($)' not in df.columns:
        print("CSV must contain 'Revenue ($)' and 'Expenses ($)' columns.")
        return

    # Calculate totals and pre-tax profit
    total_revenue = df['Revenue ($)'].sum()
    total_expenses = df['Expenses ($)'].sum()
    pre_tax_profit = total_revenue - total_expenses

    # Yearly tax: apply only if there is a pre-tax profit
    yearly_tax = TAX_RATE * pre_tax_profit if pre_tax_profit > 0 else 0.0
    after_tax_yearly_profit = pre_tax_profit - yearly_tax

    # Display yearly summary (with tax)
    print("\n--- Yearly Business Summary ---")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Expenses: ${total_expenses:,.2f}")
    if pre_tax_profit > 0:
        print(f"Pre-tax Profit: ${pre_tax_profit:,.2f}")
        print(f"Tax ({TAX_RATE*100:.1f}%): ${yearly_tax:,.2f}")
        print(f"After-tax Profit: ${after_tax_yearly_profit:,.2f}")
    elif pre_tax_profit < 0:
        print(f"Loss: ${-pre_tax_profit:,.2f}")
        print("Tax: $0.00")
    else:
        print("Break-even: No profit or loss. Tax: $0.00")

    # Calculate monthly pre-tax profit and allocate tax proportionally to months with positive profit
    df = df.copy()
    df["Profit ($)"] = df["Revenue ($)"] - df["Expenses ($)"]

    # If yearly pre-tax profit <= 0 then no tax allocation; else allocate tax proportionally to each month's positive profit
    if pre_tax_profit > 0:
        positive_profit_mask = df["Profit ($)"] > 0
        positive_total = df.loc[positive_profit_mask, "Profit ($)"].sum()
        if positive_total > 0:
            df["Monthly Tax ($)"] = 0.0
            df.loc[positive_profit_mask, "Monthly Tax ($)"] = (
                df.loc[positive_profit_mask, "Profit ($)"] / positive_total
            ) * yearly_tax
        else:
            df["Monthly Tax ($)"] = 0.0
    else:
        df["Monthly Tax ($)"] = 0.0

    df["After-Tax Profit ($)"] = df["Profit ($)"] - df["Monthly Tax ($)"]

    # Plot monthly Revenue, Expenses, Pre-tax Profit, and After-tax Profit
    plt.figure(figsize=(12, 6))
    x = df["Month"] if "Month" in df.columns else df.index.astype(str)
    plt.plot(x, df["Revenue ($)"], marker='o', label="Revenue")
    plt.plot(x, df["Expenses ($)"], marker='o', label="Expenses")
    plt.plot(x, df["Profit ($)"], marker='o', label="Pre-tax Profit")
    plt.plot(x, df["After-Tax Profit ($)"], marker='o', linestyle='--', label="After-tax Profit")

    plt.title("Monthly Business Finances (Pre-tax and After-tax)")
    plt.xlabel("Month")
    plt.ylabel("Amount ($)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # Return dataframe and summary for further use
    return {
        "dataframe": df,
        "total_revenue": total_revenue,
        "total_expenses": total_expenses,
        "pre_tax_profit": pre_tax_profit,
        "yearly_tax": yearly_tax,
        "after_tax_yearly_profit": after_tax_yearly_profit
    }

# Example call
if __name__ == "__main__":
    summary = calculate_business_finances_from_csv("sales_data.csv")
