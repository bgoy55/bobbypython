# this function should return the number of words that contain "owl"!
def owl_count(text):
    count = 0
    for word in listtext:
        #if word.find('owl') != -1:
        if "owl" in word:
            count += 1
    return count



text = "I really like owls. Did you know that an owl's eyes are more than twice as big as the eyes of other birds of comparable weight? And that when an owl partially closes its eyes during the day, it is just blocking out light? Sometimes I wish I could be an owl."
listtext = text.split()
print (listtext)
print(len(listtext))
print(owl_count(listtext))



def exclamation(instring):
    liststring = list(instring)
    for i in range(len(instring)):
        if liststring[i] == "i":
            liststring[i] = "!"
    instring = "".join(liststring) 
    return instring  

print(exclamation("Mississippi"))