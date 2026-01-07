import csv

file_path = "python-works/food nutrition/Food_Nutrition_Dataset.csv"

# Open the file safely(list of dict)
with open(file_path, "r") as fr:
    reader = csv.DictReader(fr)
    data = [row for row in reader]

# Print the raw data list
print(data)
print(len(data))

# Extract food names
food = [c.get("food_name") for c in data]
print(food)

# Extract calories as float (handle missing values)
calories = [float(c.get("calories", 0) or 0) for c in data]
print(calories)

# Find max and min calories
max_calories = max(calories)
print("Max calories:", max_calories)

min_calories = min(calories)
print("Min calories:", min_calories)

# High calorie foods (>300)
high_calories = [c.get("food_name")for c in data if float(c.get("calories", 0) or 0) > 300]
print("High calorie foods:", high_calories)

# Low calorie foods (<100)
low_calories = [c.get("food_name")for c in data if float(c.get("calories", 0) or 0) < 100]
print("Low calorie foods:", low_calories)
