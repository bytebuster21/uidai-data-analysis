import pandas as pd
import matplotlib.pyplot as plt
import os

# File Path
raw_file = "data/raw/UDISE_2022_23_Table_2.6.csv"
df = pd.read_csv(raw_file)

# Clean column names to handle the spaces and slashes
df.columns = df.columns.str.strip().str.lower()

# --- Logic for UDISE Column Names ---
# We map 'india/state/ut' to our state variable
state_col = 'india/state/ut'
data_col = 'total enrolment'

if state_col in df.columns:
    # 1. Remove the 'All India' or 'India' row if it exists so it doesn't ruin the chart scale
    df = df[~df[state_col].str.contains('India', case=False, na=False)]
    
    # 2. Clean the state names
    df[state_col] = df[state_col].str.strip().str.title()
    
    # 3. Ensure data column is numeric (removes commas if any)
    df[data_col] = pd.to_numeric(df[data_col].astype(str).str.replace(',', ''), errors='coerce')
    df = df.dropna(subset=[data_col])

    # --- Save Cleaned Data ---
    os.makedirs("data/cleaned", exist_ok=True)
    df.to_csv("data/cleaned/udise_clean.csv", index=False)

    # --- Plotting ---
    # Sorting by total enrolment to get the Top 10
    top_10 = df.nlargest(10, data_col)

    plt.figure(figsize=(12, 6))
    plt.bar(top_10[state_col], top_10[data_col], color="darkorange")
    
    plt.title("Top 10 States by Total School Enrolment (UDISE 2022-23)")
    plt.xlabel("State / UT")
    plt.ylabel("Total Enrolment")
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    plt.savefig("data/cleaned/udise_plot.png")
    print("\nSuccess! Processed UDISE data.")
    print(f"Chart saved to: data/cleaned/udise_plot.png")
else:
    print(f"Error: Could not find '{state_col}' in {df.columns.tolist()}")
