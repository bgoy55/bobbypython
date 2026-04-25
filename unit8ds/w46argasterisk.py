# sprites = ["Dig Dug", "Pooka", "Fygar"]
# player= monster_one= monster_two = sprites
# print(sprites)
# print(player)
# print(monster_one)

def mult(x,y,z):
    return x*y*z
nums = (4,2,5)
#nums = "425"
print(*nums)
result = mult(*nums)
print(result)

name = "bobby"
print(list(name))