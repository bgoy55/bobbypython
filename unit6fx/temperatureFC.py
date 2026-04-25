import tempinput as t

def fCF():
    return 1.8*t.celsius() + 32

def fFC():
    return (t.fahrenheit()-32)*5/9

print("Celsius " + str(fFC()))
print("Fahrenheit " + str(fCF()))


 
        