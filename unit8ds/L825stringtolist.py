def spell_name(name):
    return list(name)
  
name = input("enter name: ")  
print(name)
print(spell_name(name))


def parse(x):
    return ([i for i in x.split()])
     
#  L8.2.6
x =  'Python is a language for coders'
print(parse(x))


monster_one = "Pooka"
monster_two = "Fygar"

# What code goes here?

#monster_one, monster_two = monster_one, monster_two

print(str(monster_one) + " and " + str(monster_two))