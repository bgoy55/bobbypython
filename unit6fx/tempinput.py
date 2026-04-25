#Takes input of Celsius Float value with error checking
def celsius():
    reloop = True
    while reloop:
        try:
            temp = float(input("Enter Float Celsius: "))
        except:
            print("Celsius Float Decimal only ")
        else:
            reloop = False
            return temp
#Takes input of Fahrenheit Float value with error checking
def fahrenheit():
    reloop = True
    while reloop:
        try:
            temp = float(input("Enter Float Fahrenheit: "))
        except:
            print("Fahrenheit Float Decimal only ")
        else:
            reloop = False
            return temp