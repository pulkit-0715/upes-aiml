#---Lab 5
#using series in pandas
import pandas as pd

revenues = pd.Series([5555, 7000, 1980], index=["A", "B", "C"])
print(revenues.values)
print(revenues.index)
print(type(revenues.values))

city_employee_count = pd.Series({"Amsterdam": 5, "Tokyo": 8})
city_data = pd.DataFrame({"revenue": revenues, "employee_count": city_employee_count})
print(city_data)

colors = pd.Series(["red", "purple", "blue", "green", "yellow"], index=[1, 2, 3, 5, 8])

print(colors.loc[1])    # Label index: looks for the literal name '1'
print(colors.iloc[1])   # Positional index: looks for the 2nd item (index 1)
print(colors.iloc[1:3]) # Returns elements at implicit positions 1 and 2
print(colors.iloc[-2])  # Negative positional index (2nd from the end)