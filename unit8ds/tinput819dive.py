
def in_tuple():
    tscore = ()
    reloop = True
    while reloop:
        try:
            score = int(input("Enter whole number score 0-10: "))
        except:
            print("whole numbers only ")
        else:
            if (score < 0  or score > 10):
                print("Re-enter between 0-10 please: ")
            else:
                tscore = tscore + (score,)
                if len(tscore) == 3:               
                    reloop = False
                    return tscore

#print(in_tuple())
#print(type(in_tuple))
#print(type(tscore))
#print(tscore)