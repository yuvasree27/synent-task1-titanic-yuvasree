import pandas as pd

print("🔹 Titanic Data Cleaning Started...\n")

# Load dataset
df = pd.read_csv("data/train.csv")

# BEFORE CLEANING
print("📊 BEFORE CLEANING")
print("-" * 30)
print("Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

# DATA CLEANING

# Handle missing values
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)

if 'Cabin' in df.columns:
    df.drop(columns=['Cabin'], inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert data types
df['Survived'] = df['Survived'].astype(int)

# Rename columns
df.rename(columns={
    'PassengerId': 'Passenger_ID',
    'Pclass': 'Ticket_Class'
}, inplace=True)

# AFTER CLEANING
print("\n📊 AFTER CLEANING")
print("-" * 30)
print("Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

# Save cleaned data
df.to_csv("output/titanic_cleaned.csv", index=False)

print("\n✅ Cleaned dataset saved in output folder")
print("\n🎉 Data Cleaning Completed!")