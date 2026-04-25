# Create an empty dictionary
my_dictionary = {}

sentence = input("Enter sentence with words separated by spaces: ")
words = sentence.split()

#words = [x.split() for x in sentence]  for string 


#print(i)

def update_counts(count_dictionary, word):
    for i in word:
        if i in count_dictionary:
            count_dictionary[i] += 1
        else:
            count_dictionary[i] = 1

update_counts(my_dictionary, words)


print(my_dictionary)




