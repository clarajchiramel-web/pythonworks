"""
list:
   def append(value)append object to the end of the list
   def insert(index,value)
   def pop(index,-1)remove and return item at index
   def remove(object)
   def index(value)return first index of value
   def count(value)return num of occurrence of value
   def reverse()
   def sort()incase of descending order apply reverse=true
   def copy()
"""
orders=["tea","coffee","biriyani","mandhi"]
orders.insert(4,"friedrice")
print(orders)
print("=========")
orders.append("panipuri")
print(orders)
print("==========")
orders.pop(3)
print(orders)
print("==========")
orders.remove("coffee")
print(orders)
print("=========")
pos=orders.index("biriyani")
print(pos)
print("========")
pos=orders.count("tea")
print(pos)
print("=========")
orders.reverse()
print(orders)
print("=========")
orders.sort()
print (orders)

orders.sort(reverse=True)
print(orders)
print("========")
clairin_fav_colour=["red","white","black"]
akhil_fav_colour=clairin_fav_colour.copy()
print("clairin",clairin_fav_colour)
print("akhil",akhil_fav_colour)