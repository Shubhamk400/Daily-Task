'''1. Display the type of each value: -12, 0, 12.0, and the text "-12".'''
a = -12
b = 0
c = 12.0
d = "-12"
print(type(a))
print(type(b))
print(type(c))
print(type(d))
'''2. A download took 4.75 seconds. Store the time as a number,
   then store "4.75 seconds" as text. Display the type of each.'''
a = 4.75
b = "4.75 seconds"
print(type(a))
print(type(b))
'''3. Create a complex number with real part 4 and imaginary part -3.
   Display the two parts separately.'''
a = complex(4, -3)
print(a.real)
print(a.imag)
'''4. Store False in a variable and display its type. Assign the text
   "False" to the same variable and display its type again.'''
a = False
print(type(a))
a = "False"
print(type(a))

'''5. A shop has 8 notebooks in stock, and a customer wants 10.
   Display whether the stock is enough to fill the order.'''
stock = 8
order = 10
print(stock >= order)

'''6. Two boxes each weigh 5 kg. Display whether their weights are
   equal and whether their weights are different.'''
a = 5
b = 5
print(a == b)
print(a != b)


'''7. A file is 12 MB. The upload limit is 12 MB. Display whether the
   file size is within the limit, including the limit itself.'''
file_size = 12
limit = 12
print(file_size <= limit)
'''8. Two tasks took 6 seconds and 9 seconds. Display whether the first
   task took less time and whether the second task took more time.'''
a = 6
b = 9
print(a < b)
print(b > a)


'''9. Store the months May, January, March, and July in that order.
   Display the list and then display the item at index 2.'''
months = ["May", "January", "March", "July"]
print(months)
print(months[2])

'''10. Store 45, 60, 75, 90, and 100 in a list. Use a negative index
    to display the second-last value.'''
marks = [45, 60, 75, 90, 100]
print(marks[-2])
'''11. Store 12, 24, 36, 48, and 60 in a list. Use a slice to display
    the values from the second through the fourth item.'''
numbers = [12, 24, 36, 48, 60]
print(numbers[1:4])

'''12. Store five city names in a list. Display the number of items
    and a slice containing every city except the first one.'''
cities = ["Pune", "Mumbai", "Delhi", "Hyderabad", "Solapur"]
print(len(cities))
print(cities[1:])


'''13. Use the file name "report.pdf". Display the part before the dot
    and the three letters after the dot using slices.'''
file = "report.pdf"
print(file[:6])
print(file[7:])

'''14. Store "weekly" and "report" as separate strings. Join them with
    a hyphen between them and display the result.'''
a = "weekly"
b = "report"
c = a + "-" + b
print(c)
'''15. Use the text "The room is blue". Replace "blue" with "green".
    Save the result separately and display both strings.'''
text = "The room is blue"
result = text.replace("blue","green")
print(result)

'''16. Start with the text "cat dog cat". Replace every "cat" with
    "bird" and display the result.'''
animal = "cat dog cat"
new = animal.replace("cat","bird")
print(new)

'''17. Use the text "internship". Display its second-last character
    and its total number of characters.'''
char = "internship"
print(char[-2])
print(len(char))

'''18. Create a list containing "notes.txt" and "report.pdf". Add
    "photo.png" at the end and display the resulting list.'''
list = ["notes.txt","report.pdf","photo.png"]
print(list)

'''19. A queue contains Neha, Kiran, and Asha, in that order.
    Insert Dev before Kiran and display the resulting queue.'''
queue = ["Neha", "Kiran", "Asha"]
queue.insert(1, "Dev")
print(queue)

'''20. One list contains Monday and Tuesday. A second list contains
    Wednesday and Thursday. Add the days from the second list to
    the end of the first as separate items in one operation.'''
days1 = ["Monday","Tuesday"]
days2 = ["Wensaday","Thursday"]
merge = days1+days2
print(merge)

'''21. A list contains tea, coffee, tea, and juice. Find the first
    index of tea and count how many times tea appears.'''
drink = ["tea","coffee","tea","juice"]

print(drink.count("tea"))


'''22. A list contains the marks 72, 58, and 86. Correct 58 to 68 by
    its position and display the list.'''
marks = [72, 58, 86]
marks[1] = 68
print(marks)

'''23. Store 42, 17, 35, and 60 in a list. Sort it from lowest to
    highest and display it. Reverse that sorted list and display it.'''
num = [42,17,35,60]
num.sort()
print(num)
num.reverse()
print(num)
'''24. A shopping list contains milk, bread, milk, and eggs. Remove
    only the first milk by value and display what remains.'''
dairy_food = ["milk","bread","milk","eggs"]
new_dairy = dairy_food.remove("milk")
print(dairy_food)

'''25. Store Delhi, Pune, and Kochi in a list. Remove the first city
    and display both the removed city and the remaining list.'''
city = ["Delhi","Pune","Kochi",]
update_list = city.pop(0)
print(city)
print(update_list)

'''26. Store red, blue, green, and yellow in a list. Delete the two
    middle colours using one del statement and display the list.'''
colors = ["red","blue","green","yellow"]
del colors[1:3]
print(colors)
'''27. Store three file names in a list. Use clear() to empty it,
    then display the empty list and its length.'''
name = ["ganesh","dinesh","monesh"]
print(len(name))
empty_list = name.clear()
print(empty_list)
print(len(name))

'''28. Store the screen dimensions 1280 and 720 in a tuple. Display
    its type, the height using a negative index, and its length.'''

dimension = (1200,720)
print(dimension[-2],type(dimension[-2]))
print(len(dimension))
'''29. Store 12, 15, 12, and 18 in a tuple. Display a slice containing
    the middle two values. Find the first index of 12 and count
    how many times it appears.'''
num = (12,15,12,18)
print(num[1:3])
print = num.count(12)

'''30. Create a one-item tuple containing "Monday". Display the tuple
    and its type.'''

daysss = ('Monday',)

print(type(daysss))

'''31. Store the coordinates 5, 8, and 12 in a tuple. Make a new
    tuple with the middle value changed to 10. Keep the other
    entries in the same order and display both tuples.
    '''
coordinates = (5, 8, 12)
new_coordinates = coordinates[:1] + (10,) + coordinates[2:]
print(coordinates)
print(new_coordinates)
