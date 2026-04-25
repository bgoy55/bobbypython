import tinput819dive as tin

def calculate_score(tv):
    return sum(tv)/3.0
    
print("The Score is: " + str(calculate_score(tin.in_tuple())))