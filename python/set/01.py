set={2,4,"Hello",6,8,"Hello",10,3,2,4}
print(set)
print(type(set))
print(len(set))
set.add(4)
print(set)

set.discard(4)
print(set)
set.remove(6) # throws error if element not present
print(set)

if 'Hello' in set:
    print("Hello is present")
else:
    print("Hello is not present")
set.clear()
print(set)

set1={1,2,3,4,5}
# set2 = set1.copy()
set2 = {1,2,5,9,10}
set2.add(6)
print(set1)
print(set2)

#union
print(set1 | set2)
print(set1.union(set2))

#intersection
print(set1 & set2)
print(set1.intersection(set2))

#difference, no. which are present in one set but not in the other
print(set2 - set1)
print(set2.difference(set1))

#symmetric difference, no. which are present in either of the sets but not in both
print(set1 ^ set2)
print(set1.symmetric_difference(set2))