# A while loop.
# The find method.
# The len function.
# Slicing and the + operator.
# A return statement.

def remove_from_string(word,letters):
   
    reloop = True
    while reloop:
        i = word.find(letters)
        length = len(letters)
        if i != -1:
            word = word[:i] + word[i+length:]
        else:
            reloop = False
        
    return word
    
word = input("Input full string: ")
letters = input("Input string pieces to remove: ")
print(remove_from_string(word, letters))
# Unit 7.6.9
# i = word.find(letters)
    # il = i + len(letters)
    # word = word[:i] + word[i+1:]
    # return word