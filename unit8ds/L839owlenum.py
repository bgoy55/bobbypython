# this function should return the number of words that contain "owl"!
my_list = [-5, -6, -2, -8, -11]
def max_int(listv):
    max = listv[0]
    for i in listv:
        if i > max:
            max = i
    return max

print("max# is : " + str(max_int(my_list)))
        
blanklist = []
def owl_count(text):
    count = 0
    indexlist = []
    for i, word in enumerate(text):
        #if word.find('owl') != -1:
        if "owl" in word:
            indexlist.append(i+1)
            count += 1
    return count, indexlist

text = "I really like owls. Did you know that an owl's eyes are more than twice as big as the eyes of other birds of comparable weight? And that when an owl partially closes its eyes during the day, it is just blocking out light? Sometimes I wish I could be an owl."
listtext = text.split()
print (listtext)
print(len(listtext))
print(owl_count(listtext))

print(text.count("owl"))

def exclamation(instring):
    liststring = list(instring)
    for i in range(len(instring)):
        if liststring[i] == "i":
            liststring[i] = "!"
    instring = "".join(liststring) 
    return instring  

print(exclamation("Mississippi"))