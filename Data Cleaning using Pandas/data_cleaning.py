import pandas as pd

# Load dataset
df = pd.read_csv("raw_data.csv")

print("🔹 Original Data:")
print(df)

# Drop duplicates
df = df.drop_duplicates()

# Handle missing values
df['age'] = df['age'].fillna(df['age'].median())      # Fill missing age with median
df['salary'] = df['salary'].fillna(df['salary'].mean())  # Fill missing salary with mean

# Standardize column names (lowercase, no spaces)
df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\n✅ Data cleaning complete! Cleaned file saved as cleaned_data.csv")