import L843names as nm
#print(nm.get_full_name())  #prints one full name
#list of librarian catalog names are plural
last_names = []
libr_names = []
for i in range(3):
    libr_names.append(nm.get_full_name()[-1])
    #last_names.append(libr_names[i][-1])
#last_names.sort(key=str.lower)  
print("Library's list of last names: ")
print(libr_names)
#last_names.sort(reverse=True)
#print(last_names)


