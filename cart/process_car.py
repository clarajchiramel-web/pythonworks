file_path="python-works/cart/cart_items_100 (6).csv"
fr=open(file_path,"r")

import csv
reader=csv.DictReader(fr)

data=[row for row in reader]

order_summary={}

for o in data:
    title=o.get("title")
    qty=int(o.get("quantity"))

    if title in order_summary:
        order_summary[title]+=qty
    else:
        order_summary[title]=qty    

print(order_summary)        

max_value = max(order_summary.values())
max_users = [k for k, v in order_summary.items() if v == max_value]
print(max_users)

min_value = min(order_summary.values())
min_users = [k for k, v in order_summary.items() if v == min_value]
print(min_users)


