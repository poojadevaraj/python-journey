import pandas as pd

# Read the Excel file
file_path = r"c:\Users\MT061\PycharmProjects\PythonProject\Training\Beginner\project2\details.xlsx"
   # <-- change to your file name
df = pd.read_excel(file_path)

print("Column Headings:")
for col in df.columns:
    print(col)

print("\n--- Data in Excel ---\n")

# Print each row with headings
for index, row in df.iterrows():
    print(f"Row {index + 1}:")
    for col in df.columns:
        print(f"{col}: {row[col]}")
    print("----------------------")
