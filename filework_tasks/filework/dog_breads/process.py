import csv

file_path = "python-works/filework_tasks/filework/dog_breads/dog_breeds.csv"

fr = open(file_path, "r")
reader = csv.DictReader(fr)
data = [row for row in reader]

# How many dog breeds are in the dataset?
print("Total breeds:", len(data))

#List all unique countries of origin
countries = set(row["Country of Origin"] for row in data)
print(countries)

#print german breeds
german_breeds = [row["Breed"] for row in data if row["Country of Origin"] == "Germany"]
print(german_breeds)

#print french breeds
french_breeds = [row["Breed"] for row in data if row["Country of Origin"] == "France"]
print("Breeds from France:", french_breeds)

#black fur beeds
black_fur_breeds = [row["Breed"] for row in data if "Black" in row["Fur Color"]]
print("Breeds with Black fur:", black_fur_breeds)

#List all breeds with longevity more than 12 years
long_lived_breeds = [row["Breed"] for row in data if int(row["Longevity (yrs)"].split("-")[1]) > 12]
print("Breeds living more than 12 years:", long_lived_breeds)

#List all breeds from England
english_breeds = [row["Breed"] for row in data if row["Country of Origin"] == "England"]
print("Breeds from England:", english_breeds)

#List all breeds with “Loyal” character trait
loyal_breeds = [row["Breed"] for row in data if "Loyal" in row["Character Traits"]]
print("Loyal breeds:", loyal_breeds)

#List all breeds with “Hip dysplasia” health issue
hip_dysplasia_breeds = [row["Breed"] for row in data if "hip dysplasia" in row["Common Health Problems"].lower()]
print("Breeds prone to hip dysplasia:", hip_dysplasia_breeds)