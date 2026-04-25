# update the function body to return `string`, but with the character at
# `index` replaced by `letter`

def replace_at_index(vstring, vindex, vletter):
    wstring = vstring[:vindex] + vletter + vstring[vindex+1:]
    return wstring

instring=input("input a word: ")
index = int(input("Enter number for index: "))
vletter = input("Enter replacement letter: ")

print("new word: " + replace_at_index(instring, index, vletter))
        



