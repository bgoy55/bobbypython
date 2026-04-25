# Create an empty dictionary
my_dictionary = {}

# Set particular keys and values directly
my_dictionary["Jon"] = "6262222222"
my_dictionary["Kar"] = "6263333333"
my_dictionary["Bob"] = "6261111111"

# Use the keys to print the associated values

reloop = True
while reloop:
    x = input("Enter name as a key for dictionary: ")
    if x == "":
        reloop = False
    elif x in my_dictionary:
        print(my_dictionary[x])
    elif x not in my_dictionary:
        phone = input("Enter a Phone Number for this new Key: ")
        my_dictionary[x] = phone

print(my_dictionary)

