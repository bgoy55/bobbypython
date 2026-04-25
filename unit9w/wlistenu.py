# months_of_year = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
# too many values to unpack; needs enumerate for with 
#                             index and month indices vars
# for index, month in (months_of_year):
#     print("Month " + str(index+1) + ": " + month)

# months_of_year = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
#index not defined
# for month in enumerate(months_of_year):
#     print("Month " + str(index+1) + ": " + month)

# months_of_year = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
#month index offset but works
# for index, month in enumerate(months_of_year):
#     print("Month " + str(index) + ": " + month)

months_of_year = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

for index, month in enumerate(months_of_year):
    print("Month " + str(index+1) + ": " + month)