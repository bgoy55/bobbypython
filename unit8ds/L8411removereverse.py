#remove_sort_reverse(["eggplant", "apple", "zucchini", "rambutan", "grapefruit"])
my_list = ["eggplant", "apple", "zucchini", "Rambutan", "grapefruit"]

def remove_sort_reverse(listv):
    if "eggplant" in listv: 
        listv.remove("eggplant")
    listv.sort(key=str.lower)
    #listv.reverse()
    return listv
        
print(remove_sort_reverse(my_list))
