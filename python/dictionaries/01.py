# Immutable data types are hashable and can be used as keys in a dictionary.
dict1 = {101:"rishi","hello":"world",3:"python",3.14:"pi",True:"boolean"}
print(dict1)
print(type(dict1))
print(len(dict1))

print(dict1[3])
print(dict1[3.14])

studentDict = {1:"raj",2:"Raju",3:"shiv",4:"smith"}
studentDict[5]="mahesh"
studentDict[2]="Ramesh"
print(studentDict)

keyVariableDict = dict(raj=1,shiva=4)
print(keyVariableDict)

studentDict.pop(1)
del studentDict[2]
print(studentDict)

# get value
print(studentDict[3])
print(studentDict.get(3))

newStudentDict = studentDict.copy()
newStudentDict[201]="Accepted"
print(newStudentDict)
print(studentDict)

# Get value 
# Both key and value
for key,value in newStudentDict.items():
    print(key,value)

# Key
for key in newStudentDict.keys():
    print(key)

#value
for value in newStudentDict.values():
    print(value)


listName = ["rishi","raj","shiva","pooja","lucy","raju","shiv","raj","raj"]
freq={}

for name in listName:
    if name not in freq:
        freq[name]=1
    else:
        freq[name]+=1

print(freq)
