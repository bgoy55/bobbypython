# blanklist = []
# def owl_count(text):
#     count = 0
#     indexlist = []
#     for i, word in enumerate(listtext):
#         #if word.find('owl') != -1:
#         if "owl" in word:
#             indexlist.append(i+1)
#             count += 1
#     return count, indexlist

text = "I really like owls. Did you know that an owl's eyes are more than twice as big as the eyes of other birds of comparable weight? And that when an owl partially closes its eyes during the day, it is just blocking out light? Sometimes I wish I could be an owl."
listtext = text.split()
print (listtext)
numbers = []
#[numbers.append(i+1) for i, word in enumerate(listtext) if "owl"in word]
#[numbers.append(i+1) for i, word in enumerate(text.split()) if "owl"in word]
numbers = [i+1 for i, word in enumerate(text.split()) if "owl"in word]
print(numbers)


