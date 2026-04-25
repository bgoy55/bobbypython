# update this function to return the number of times `second` appears in `first`!
def count_occurrences(word, character):
    count = 0
    for i in range(len(word)):
        if character == word[i]:
            count +=1
    return count

def count2(word, character):
    count = 0
    for letter in word:
        if character == letter:
            count +=1
    return count
    
instring = input("enter string: ")
inchar = input("enter single character to search in string: ")
print("hits = " + str(count_occurrences(instring,inchar)))

in2string = input("enter string: ")
in2char = input("enter single character to search in string: ")
print("hits = " + str(count2(in2string,in2char)))