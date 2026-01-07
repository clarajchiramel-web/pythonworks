#create a dict menu_item with keys as name of item and value  as price

menu_item = {
    "Tea": 10,
    "Coffee": 20,
    "Sandwich": 100,
    "Burger": 180,
    "Pizza": 150,
    "wrap":130
}
#display all keys
for k in menu_item.keys():
    print(k)
#display all values 
for v in menu_item.values():
    print(v)   
#disply all key values
for k,v in menu_item.items():
    print(k,v)
#display all menu_list avaiable under rs 50

for k,v in menu_item.items():
    if v<50:
        print(k,v)

#fetch price of elephant_foot_yam
item_price=menu_item.get("elephant_foot_yam",0)
print(item_price)        
#chk item tea iF exist if exist upadate price as current price+15

if "Tea" in menu_item:
    menu_item["Tea"]+=15
print(menu_item)