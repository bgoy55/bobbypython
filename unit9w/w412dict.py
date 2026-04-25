rainfall = {}

rainfall["June"] = 4
rainfall["July"] = 3.5
rainfall["August"] = 3.6

print(rainfall["July"])
print(rainfall)

if rainfall.get("July") is not None:
    print("Exists")
else:
    print("does not exist")
    
print(type(rainfall.items()))
print(list(rainfall.items())[0])  #prints 1 dict item
# print(rainfall.keys())           #prints all dict key
#print(rainfall.values())            #prints all dict value
# print(list(rainfall.keys())[0])     #prints 1 dict key
# print(list(rainfall.values())[0])    #prints 1 dict value

for key in rainfall:
    print("key: " + str(key))
    print("value: " + str(rainfall[key]))