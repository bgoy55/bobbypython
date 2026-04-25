s = ()
def errorcheck():
    global s
    good = False
    while not good:
        try:
            s = tuple(map(int, input().split()))
            return s
        except:
            print("Only enter numbers. Try again.")
s = errorcheck()
def countscore(t):
    return float(sum(t)/len(t))
print(countscore(s))