import turtle as t
magic = 10
reloop = True
while (reloop):
    num = int(input("input number between 1-10: ").strip())
    if num == magic:
        #print("magic " + str(num))
        t.pendown()
        t.color('green')
        t.right(40)
        t.pensize(5)
        t.forward(20)
        t.left(80)
        t.forward(40)
        
        reloop = False
    elif num < 1 or num > 10:
        print("between 1-10: ")
    else:
        print("good try but not the magic #:" + str(num))
t.done()
    