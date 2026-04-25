# swap_lists
# -----
# This function takes two lists of equal length 
# as arguments and swaps their values.
def swap_lists(first, second):
    # Write your code here...
    first, second = second, first
        
    print(type(first))
    print("middle swap")
    print("list_one: " + str(first))
    print("list_two: " + str(second))

list_one = [1, 2, 3]
list_two = [4, 5, 6]

print("Before swap")
print("list_one: " + str(list_one))
print("list_two: " + str(list_two))

swap_lists(list_one, list_two)

print("After swap")
print("list_one: " + str(list_one))
print("list_two: " + str(list_two))