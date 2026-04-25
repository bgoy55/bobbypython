my_string = input("Enter a word: ")
paert_to_remove = input("Enter a part of the word to remove: ")

print( ''.join(my_string.split(paert_to_remove)) )