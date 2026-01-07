import csv

file_path = "python-works/filework_tasks/filework/winterfashion/Winter_Fashion_Trends_Dataset.csv"

with open(file_path, "r") as fr:
    reader = csv.DictReader(fr)
    data = [row for row in reader]

print(len(data))

#print brand names
brand_names = [row.get("Brand") for row in data]
print(brand_names)
#print material names
materials = [row.get("Material") for row in data]
print(materials)
#print all colours
colors = [row.get("Color") for row in data]
print(colors)
#print price<500
cheap_products = [row for row in data if float(row.get("Price", 0)) < 500]
print(cheap_products)
#count trending items
trending_items=[d for d in data if d.get("Trend_Status")=="Trending"]
print("trending items count",len(trending_items))
#trend stataus catagory
status=list({d.get("Trend_Status")for d in data})
print("Trend Status=",status)
#count items for women
women_items=[d for d in data if d.get("Gender")=="Women"]
print("women items count=",len(women_items))
#count items for men
men_items=[d for d in data if d.get("Gender")=="Men"]
print("men items count=",len(men_items))
#price>500
expensive = [d.get("Category") for d in data if float(d.get("Price(USD)")) > 500]
print("Expensive items =", expensive)