#create a dict product with keys
#code,title,catagory,price,avl_qty
product={"code":9997,"title":"classmates","catagory":"books","price":25,"avl_qty":20}

print(product["title"])

if "price" in product:
    print(product["price"])
else:
    print("key not exist")  

#add stock as 50 if stock not exist else update stock as 25

if "stock" in product:
    product["stock"]+=50

else:
    product["stock"]=25

print(product)        