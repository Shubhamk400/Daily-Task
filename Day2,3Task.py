'''Day 2 
1.Display the Python type of each value: 25, 25.0, the text "25",
   and the Boolean value True.'''

a = 25
b = 25.0
c = "25"
d = True
print(a,b,c,d)

'''2. Create a complex number with real part 10 and imaginary part 5.
   Display its type, its real part, and its imaginary part.'''

a =10j+5j
print(type(a))
'''3. Display the types of the Boolean value False and the text "False".'''
a = False
b = "False"
print(type(a))
print(type(b))

'''4. Give a variable the number 10 and display its type. Give the same
   variable the text "Ten" and display its type again.'''
a = 10
print(type(a))
a = "Ten"
print(type(a))

'''5. Two students scored 75 and 60. Display whether the scores are equal.'''
stud1 = 75
stud2 = 60
if stud1 == stud2:
    print("student csore is eual:-")
else:
        print("score was not eual...")
'''6. Two files are 8 MB and 5 MB. Display whether their sizes are different.'''
file1 = 8
file2 = 5
if file1==file2:
      print("both file size is equal")
else:
    print("their size are different...")
    '''Ravi is 20 and Anita is 22. Display whether Ravi is younger than Anita
   and whether Anita is older than Ravi.'''
    ravi = 20
    anita = 22
    if ravi<= anita:
          print("Anita is older than ravi")
          '''A student scored 40 and the pass mark is 40. Display whether the
   score is greater than or equal to the pass mark'''
          Stud_score = 40
          pass_mark = 40
          if Stud_score >= pass_mark:
                print("yes")

'''9. A bag weighs 15 kg and the limit is 15 kg. Display whether the bag's
   weight is less than or equal to the limit.'''
bag_weight = 15
limit = 15
if bag_weight >= limit:
      print("Yes...")

'''10. Store the names in a list and display them in the given order.'''
name = ["shub","kartik","ratan","naveen"]
print(name)
'''11. Display the third name using a positive index.'''
print(name[2])
'''12. Display the second-last name using a negative index.'''
print(name[-2])
'''13. Use one slice to display the first three names, then another
    slice to display the last two names.'''
print(name[0:3])
print(name[-2:])

'''14. Display the total number of names. Then display the first name
    using indexing and a one-item list containing it using slicing.
    Show the type of both results.'''
print(len(name))
first_name = name[0]
print(first_name)
print(type(first_name))
first_list = name[0:1]
print(first_list)
print(type(first_list))
'''15. From the word "Python", display the first character, the last
    character, and the number of characters.'''
word = "python"
print(word[0])
print(word[-1])
print(len(word))

'''16. Take a slice of "Python" that gives "yth" and display it.'''
print(word[1:4])

'''17. Store "Raju" and "Kumar" separately. Join them with one space
    and display the full name.'''
name1 ="Raju"
name2 = "Kumar"
result = name1+name2
print(result)

'''18. Start with "Raju Kumer". Use replace() to correct the surname to
    "Kumar". Save the result separately and display both strings.'''
name = "Raju kumer"
correct_name = name.replace("kumer" , "kumar")
print(name)
print(correct_name)

'''19. In the text "red red blue", replace every "red" with
    "green". Display the new text.'''
colors = "red red blue"
change_color = colors.replace("red", "green")
print(colors)
print(change_color)

'''20. Create a list containing Raju and Ram. Add Arun at the end
    and display the list.'''
names = ["Raju", "Ram"]
names.append("Arun")
print(names)


'''21. Create a list containing Raju, Ram, and Arun. Insert Anita
    immediately before Ram and display the list.'''
names = ["Raju", "Ram", "Arun"]
names.insert(1, "Anita")
print(names)

'''22. Start with a list containing Raju and Ram. Add Anita and Arun
    as separate items using one call to extend(). Display the list.'''
names = ["raju","ram"]
names.extend(["Anita","Arun"])
print(names)
'''23. Create a list containing Ram, Anita, Ram, and Arun. Find the
    index of the first Ram and count how many times Ram appears.'''
names = ["Ram", "Anita", "Ram", "Arun"]
print(names.index("Ram"))
print(names.count("Ram"))
'''24. Store 70, 85, 90, and 75 in a list. Display the second mark,
    a slice containing the first two marks, and the list's length.'''
marks = [70, 85, 90, 75]

print(marks[1])
print(marks[0:2])
print(len(marks))

'''Update
25. Create a list containing Raju, Ram, and Anita. Replace Ram
    with Ramesh using its position. Display the list and its length.'''
names = ["Raju", "Ram", "Anita"]
names[1] = "Ramesh"
print(names)
print(len(names))
'''26. Put 80, 65, 90, and 75 in a list. Sort the marks from lowest
    to highest and display the list.'''
marks = [80, 65, 90, 75]
marks.sort()
print(marks)

'''27. Create a list containing 80, 65, and 90 in that order. Reverse
    its current order and display the list.'''
marks = [80, 65, 90]
marks.reverse()
print(marks)

'''Delete
28. Create a list containing Ram, Anita, Ram, and Arun. Remove the
    first Ram by value and display the remaining names.'''
names = ["Ram", "Anita", "Ram", "Arun"]
names.remove("Ram")
print(names)

'''29. Create a list containing Raju, Ram, and Anita. Use pop() to
    remove the item at index 1. Display the removed item and the list.'''
names = ["Raju", "Ram", "Anita"]
del_name = names.pop(1)
print(del_name)
print(names)

'''30. Create a list containing Raju, Ram, and Anita. Use pop() with
    no index. Display the removed item and the remaining list.'''
names = ["Raju", "Ram", "Anita"]
del_name = names.pop()
print(del_name)
print(names)

''''31. Create a list containing Raju, Ram, Anita, and Arun. Use one
    del statement with a slice to delete the first two names.
    Display the remaining list.'''
names = ["Raju", "Ram", "Anita", "Arun"]
del names[:2]
print(names)

'''32. Create a list with three names. Empty it using clear(), then
    display the list and its length.'''
names = ["Raju", "Ram", "Anita"]
names.clear()
print(names)
print(len(names))

'''Topic 3 — Tuples: Creation, Reading, and Immutability

33. Store 1920 and 1080 in a tuple. Display the type, the first
    value, the last value, and the length.'''
resolution = (1920, 1080)
print(type(resolution))
print(resolution[0])
print(resolution[-1])
print(len(resolution))

'''34. Create a tuple containing 80, 90, 80, and 75. Use a slice to
    display the last two scores as a tuple.'''
scores = (80, 90, 80, 75)
print(scores[-2:])

'''35. Use a tuple containing 80, 90, 80, and 75. Count how often
    80 appears and find the index of its first occurrence.'''
scores = (80, 90, 80, 75)
print(scores.count(80))
print(scores.index(80))

'''36. Create a tuple containing only the score 80. Display the
    tuple and its type.'''
score = (80)
print(score)
print(type(score))


'''37. Start with a tuple containing 70, 85, and 90. Create a new
    tuple with the first score corrected to 75 and the other
    scores in the same order. Display both tuples.'''
scores = (70, 85, 90)
new_scores = (75,) + scores[1:]
print(scores)
print(new_scores)

p