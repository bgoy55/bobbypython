#Get number of names for whole name counting first middle and last name from 2 (no middle name) to many middle names
def get_full_name():
    reloop = True
    while reloop:
        in_num = input("How many names do you have in a full name: first middle and last? ")
        if in_num.isdigit() == True:
            in_num = int(in_num)
            if in_num >= 2:
                reloop = False
            
    names = []  #stores first middle(s) and last name
    for i in range(in_num):
        in_name = input("Enter name # " + str(i+1) + ": ") #single input name
        #in_name = input("Enter name ")
        names.append(in_name)
    print(names)
    print("First Name: " + names[0])
    for j in range(1,len(names)-1):
        print("Middle Name: " + names[j])
    print("Last Name: " + names[-1])
    return names
    
