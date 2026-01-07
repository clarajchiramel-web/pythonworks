"""
class dictionary:
     def keys()#return all keys
     def values()#return all values
     def items()#both key and value
     def get(key)#to get the value
     def pop(key)#to remove
"""

tressure= {
          "box1":"gold",
          "box2":"silver",
          "box3":"diamond" ,
          "box4":"platinum"
}
for k in tressure.keys():
    print("keys",k)

for v in tressure.values():
    print("values",v)

for k , v in tressure.items():
    print(k,v)    

box2_value=tressure.get("box3")
print(box2_value)    

tressure.pop("box3")
print(tressure)