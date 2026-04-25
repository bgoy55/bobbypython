# use `in` to determine if `word` contains any vowels!
tvowel = ("a", "e", "i", "o", "u")

def contains_vowel(word):
    vowelexist = False
    for i in range(len(word)):
        for v in tvowel:
            if v == word[i]:
                return True
    return vowelexist        
    

inword = input("enter word: ")
if contains_vowel(inword):
    print("There is a vowel")
else:
    print("no vowel")