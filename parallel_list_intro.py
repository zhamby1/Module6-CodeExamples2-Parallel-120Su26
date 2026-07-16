#this example will use bank balances and names to relate data

#parallel lists work the same way as normal lists, they just share an index
people = ["Aly", "Zach", "Tim"]
bank_balances = [1000.00,500.00,800.00]

#if you are displaying parallel lists, we usually have us a more traditional for loop instead of the normal for in
#so we will use a range loop to grab our data
#and then we will print the values like this: print(people[0]) but instead will use our loop variable

#we pick one list, and as long as its the same size as the other lists, we can use the len() function

#for create_loop_variable starting at 0 in range of the length of the list
for index in range(len(people)):
    print(people[index], "has a balance of", bank_balances[index])