names = [
    "Maya Angelou",
    "Chimamanda Ngozi Adichie",
    "Tobias Wolff",
    "Sherman Alexie",
    "Aziz Ansari"
]

# Your code here...
last = [x.split()[-1] for x in names]
#sort is a method while sorted is the function
print(sorted(last)) #this does not change last to sorted order, just returns it
#or
last.sort(reverse=True)  #this changes last to reverse order
print(last)

list_of_strings = ["a", "2", "7", "zebra"]

def safe_int(in_char):
    if in_char.isdigit()== True:
        in_char = int(in_char)
    else:
        in_char = 0
    return in_char

print([safe_int(x) for x in list_of_strings])
            