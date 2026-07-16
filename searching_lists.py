#to search through a list in opython we can use the in operator like in our for in loop
#but instead of looping use a for loop we can check if a value is IN a list
party_people = ["Zach", "Aly", "Tim", "Jenny"]

#we can ask the user to see if there is someone in the list
find_name = input("Give me a name you wish to find ")

#if we find the name display name found
if find_name in party_people:
    print("Found")

    #when searching for a value, if you find it in a list, you can also grab its index..aka where the value is located in a list
    #if you want to see the index something is at, you can use the .index() function and put that search term in the parenthesis
    found_name_index = party_people.index(find_name)
    print(found_name_index)

    #then i could modify the value if I wanted to using the index values
    party_people[found_name_index] = input("Please enter the name you wish to change this value to ")


else:
    print("Not Found")

print(party_people)