import pandas as pd

# Create a DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Paris', 'London']
}

df = pd.DataFrame(data)

# Display the DataFrame
print("Original DataFrame:")
print(df)

# Add a new column
df['Salary'] = [70000, 80000, 90000]

# Display the DataFrame after adding a new column
print("\nDataFrame after adding the Salary column:")
print(df)

# Filter the DataFrame based on a condition
filtered_df = df[df['Age'] > 28]

# Display the filtered DataFrame
print("\nFiltered DataFrame (Age > 28):")
print(filtered_df)

