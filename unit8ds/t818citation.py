my_tuple = ("Martin", "Luther", "King, Jr.")  #1st middle last

def citation(t):
    #print(t)
    t = t[2] + ', ' + t[0] + ' ' + t[1]
    return t

print(citation(my_tuple))


def calculate_score():
    xlist = [x  for x in range (27,30)]
    total = float (xlist[0] + xlist[1] + xlist[2])/3.0
    return total

print(calculate_score())

#numbers = [x % 3 == 0 for x in range(3, 9)]
#print(numbers)

judge_scores = (29, 28, 27)
def calculate_score2(judge_scores):
    sum = 0
    for x in judge_scores:
        sum = x + sum
    return sum/3.0

print(calculate_score2(judge_scores))