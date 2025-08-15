# Define two sets
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

# Union
union_result = set_a.union(set_b)
print("Union:", union_result)

# Intersection
intersection_result = set_a.intersection(set_b)
print("Intersection:", intersection_result)

# Difference
difference_result = set_a.difference(set_b)
print("Difference (set_a - set_b):", difference_result)

# issubset
is_subset = set_a.issubset(set_b)
print("Is set_a a subset of set_b?", is_subset)

# in
print("Is 3 in set_a?", 3 in set_a)

# not in
print("Is 2 not in set_b?", 2 not in set_b)
