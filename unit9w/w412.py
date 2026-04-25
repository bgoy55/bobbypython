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
print(list(rainfall.items())[0])
# print(rainfall.keys())
#print(rainfall.values())
# print(list(rainfall.keys())[0])
# print(list(rainfall.values())[0])

for key in rainfall:
    print("key: " + str(key))
    print("value: " + str(rainfall[key]))