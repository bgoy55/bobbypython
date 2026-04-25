a = [1,2,3,4,5,6,7,8,9,10]
b = ["#"+str(i)+" "+str(l) for i, l in enumerate(a) if i%2]
print(b)

numbers = [x for x in range(1,11) if x%3 ==0]
print(numbers)

numbers = [x%3==0 for x in range(1,11)]
print(numbers)

print("--------------------")
numbers = ["Is " + str(x) + " divisible by 3: " + str(x%3==0) for x in range(1,11)]
print(numbers)




