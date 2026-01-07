"""
collection set methods:
    def union(set_object)all elements
    def intersection(set_object)common elements
    def difference (set_object)seta-setb
    def issuperset()
    def issubset()
    def symmetric difference()(union-intersection)
    def add()
    def update()
"""
barath_foods={"tea","coffee","boost","meals","masala"}
pathans_foods={"tea","coffee","panipuri","dessert"}

all_foods=barath_foods.union(pathans_foods)
print(all_foods)
common_foods=barath_foods.intersection(pathans_foods)
print(common_foods)
unique_foods=barath_foods.difference(pathans_foods)
print(unique_foods)
print("=========")
set_a={100,200,300}
set_b={100,200}
print(set_a.issuperset(set_b))
print(set_b.issubset(set_a))
print("===========")
symm_diff=set_a.symmetric_difference(set_b)
print(symm_diff)
print("==========")
set_a.add(500)
print(set_a)
set_a.update(set_b)
print(set_a)