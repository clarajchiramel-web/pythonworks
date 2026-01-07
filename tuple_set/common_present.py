set_a = {1, 2, 3, 4, 5}
set_b= {4, 5, 6, 7, 8}


symm_diff=set_a.symmetric_difference(set_b)
print(symm_diff)

common=set_a.intersection(set_b)
print(common)

unique=set_a.difference(set_b)
print(unique)