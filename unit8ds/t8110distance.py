import math
import tin8110 as tin
#print(tin.in_tuple())
print("enter coordinates of point 1: ")
p1=tin.in_tuple()
print("enter coordinates of point 2: ")
p2=tin.in_tuple()
def distance(p1,p2):
    return math.sqrt((pow((p2[0]-p1[0]),2) + pow((p2[1]-p1[1]),2)))

print(distance(p1,p2))
    