vehicles = [
    {"name": "Swift", "brand": "Maruti Suzuki", "price": 650000, "model": 2021, "color": "White", "fuel_type": "Petrol"},
    {"name": "Baleno", "brand": "Maruti Suzuki", "price": 820000, "model": 2022, "color": "Blue", "fuel_type": "Petrol"},
    {"name": "Creta", "brand": "Hyundai", "price": 1500000, "model": 2023, "color": "Black", "fuel_type": "Diesel"},
    {"name": "i20", "brand": "Hyundai", "price": 950000, "model": 2021, "color": "Red", "fuel_type": "Petrol"},
    {"name": "Seltos", "brand": "Kia", "price": 1600000, "model": 2023, "color": "Silver", "fuel_type": "Diesel"},
    {"name": "Sonet", "brand": "Kia", "price": 1200000, "model": 2022, "color": "Grey", "fuel_type": "Petrol"},
    {"name": "Harrier", "brand": "Tata", "price": 1900000, "model": 2023, "color": "White", "fuel_type": "Diesel"},
    {"name": "Nexon", "brand": "Tata", "price": 1200000, "model": 2022, "color": "Blue", "fuel_type": "Petrol"},
    {"name": "Punch", "brand": "Tata", "price": 800000, "model": 2023, "color": "Green", "fuel_type": "Petrol"},
    {"name": "XUV700", "brand": "Mahindra", "price": 2200000, "model": 2023, "color": "Black", "fuel_type": "Diesel"},
    {"name": "Thar", "brand": "Mahindra", "price": 1700000, "model": 2022, "color": "Red", "fuel_type": "Petrol"},
    {"name": "Scorpio N", "brand": "Mahindra", "price": 2000000, "model": 2023, "color": "White", "fuel_type": "Diesel"},
    {"name": "City", "brand": "Honda", "price": 1500000, "model": 2021, "color": "Silver", "fuel_type": "Petrol"},
    {"name": "Amaze", "brand": "Honda", "price": 900000, "model": 2022, "color": "Grey", "fuel_type": "Petrol"},
    {"name": "Kiger", "brand": "Renault", "price": 800000, "model": 2021, "color": "Blue", "fuel_type": "Petrol"},
    {"name": "Duster", "brand": "Renault", "price": 1300000, "model": 2020, "color": "Brown", "fuel_type": "Diesel"},
    {"name": "EcoSport", "brand": "Ford", "price": 1100000, "model": 2021, "color": "White", "fuel_type": "Petrol"},
    {"name": "Endeavour", "brand": "Ford", "price": 3600000, "model": 2020, "color": "Black", "fuel_type": "Diesel"},
    {"name": "Altroz", "brand": "Tata", "price": 950000, "model": 2022, "color": "Golden", "fuel_type": "Petrol"},
    {"name": "Venue", "brand": "Hyundai", "price": 1300000, "model": 2023, "color": "Red", "fuel_type": "Petrol"}
]
#display vehcle names whose color = red
Red_vehicles = [v["name"] for v in vehicles if v["color"] == "Red"]
print(Red_vehicles)
# display vehicles names  whose model 2022
vehicle_name=[v["name"] for v in vehicles if v["model"]==2022]
print(vehicle_name)
# display diesel vehile names
diesel = [v["name"] for v in vehicles if v["fuel_type"].lower() == "diesel"]
print(diesel)
# display all vehicle price
prices = [v["price"] for v in vehicles]
print(prices)
# display vehicle names whose price > 10lac
vehicle_name=[v["name"] for v in vehicles if v.get("price")>1000000]
print(vehicle_name)
# display tata vehicle names
vehicle_name=[v["name"] for v in vehicles if v["brand"]=="Tata"]
print(vehicle_name)
# display tata vecle whose model 2022
model=[v["name"] for v in vehicles if v["brand"].lower() == "tata" and v["model"] == 2022]
print(model)
# display vehcle availabe at lowest price
lowest_price = min(v["price"] for v in vehicles)
lowest_price_vehicles = [v["name"] for v in vehicles if v["price"] == lowest_price]
print(lowest_price_vehicles)
# dsipaly prices of maruthi suzuki vehicles
prices=[v["price"] for v in vehicles if v["brand"].lower() == "maruti suzuki"]
print(prices)
# display hundayi vehicle names avaiale at > 5lac
vehicle_name = [
    v["name"] 
    for v in vehicles 
    if v["brand"].lower() == "hyundai" and v["price"] > 500000
]

print(vehicle_name)

# display vehicle names whose model in range of 2022 - 2024
vehicle_name = [v["name"] for v in vehicles if 2022 <= v["model"] <= 2024]
print(vehicle_name)
# which brand have most number of vehicle
brand_count = {}
for v in vehicles:
    brand = v["brand"]
    brand_count[brand] = brand_count.get(brand, 0) + 1
print(brand_count)
most_brand = max(brand_count, key=brand_count.get)
most_brand_vehicles = [v["name"] for v in vehicles if v["brand"] == most_brand]
print("Brand with most vehicles:", most_brand)
print("Vehicles:", most_brand_vehicles)
# costly vehicle availabe in mahindra and tata
selected = [v for v in vehicles if v["brand"] in ["Tata", "Mahindra"]]
max_price = max(v["price"] for v in selected)
costly_vehicles = [v["name"] for v in selected if v["price"] == max_price]

print("Costliest vehicle(s):", costly_vehicles)
print("Price:", max_price)
# which model has most number of vehicles
model_count={}
for v in vehicles:
    model=v["model"]
    model_count[model]=model_count.get(model,0)+1
print(model_count)    
most_model = max(model_count, key=model_count.get)
most_model_vehicles = [v["name"] for v in vehicles if v["model"] == most_model]
print("model with most vehicles:", most_model)
print("Vehicles:", most_model_vehicles)
