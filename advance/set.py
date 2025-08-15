# set:unorder,mutable,no duplicate

set1={
    4,5,4,3,5,33,4
}
# print(set1)
myset=set(" ")
myset.add("tkiet")
myset.add("rit")
myset.add("dyp")

# print(myset)
# print(myset.pop())
# print(myset)

# # union and intersection

odd={1,3,5,7,9,11}
even={2,4,6,8,10}
prime={2,3,5,7,11}
i=odd.symmetric_difference(prime)
print(i)
k=odd.intersection(prime)
print(k)

set1={1,2,3,4,5,6,7,8,9}
set2={1,2,3,4,5,56}
diff=set2.difference(set1)
print(diff)
syme=set1.symmetric_difference(set2)
print(syme)

set1.update(prime)
print(set1)

print(set2.issuperset(set1))

set1=set2.copy()
print(set1)

set2.add(23)
print(set2)
print(set1)

# frozen set:-
