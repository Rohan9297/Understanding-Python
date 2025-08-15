# Initial set
s = {1, 2, 3}
print("Original set:", s)

# 1. Adding and Removing Elements
s.add(4)         # Add element to set
s.remove(2)      # Remove element from set
print("Set after adding 4 and removing 2:", s)

# Other ways to add/remove elements
s.update([5, 6]) # Add multiple elements
s.discard(1)     # Remove element if present (no error if not present)
print("Set after update and discard operations:", s)

# Resetting s to {1, 2, 3, 4} for further examples
s = {1, 2, 3, 4}
another_set = {3, 4, 5, 6}

# 2. Union (Elements in either set)
union_set = s|another_set
print("Union of sets:", union_set)

# 3. Intersection (Elements in both sets)
intersection_set = s&another_set
print("Intersection of sets:", intersection_set)

# 4. Difference (Elements in `s` but not in `another_set`)
difference_set = s-another_set
print("Difference of sets (s - another_set):", difference_set)

# 5. Symmetric Difference (Elements in either set, but not in both)
symmetric_difference_set = s^another_set
print("Symmetric difference of sets:", symmetric_difference_set)

# 6. Subset and Superset Checks
print("Is `s` a subset of `another_set`?", s.issubset(another_set))
print("Is `s` a superset of `{3, 4}`?", s.issuperset({3, 4}))

# 7. Disjoint Check (True if `s` and `another_set` have no elements in common)
disjoint_set = {7, 8}
print("Is `s` disjoint with `{7, 8}`?", s.isdisjoint(disjoint_set))

# 8. Clear the Set (Removes all elements)
s.clear()
print("Set after clearing:", s)

# 9. Copying a Set
s = {1, 2, 3, 4}
copy_set = s.copy()
print("Copied set:", copy_set)

# 10. Frozen Set (Immutable Set)
frozen_set = frozenset(s)
print("Frozen set:", frozen_set)
# frozen_set.add(5)  # This will raise an AttributeError because frozensets are immutable
