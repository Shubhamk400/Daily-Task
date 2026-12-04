'''1. Write a function that takes a name and age, then displays a sentence about the person.'''
def m1(name,age):
	print(name,age)
m1("shubham",23)
	
'''2. Write a function that takes a number and returns its last digit.'''
def get_last_digit(num):
	return abs(num) % 10

print(get_last_digit(482))
print(get_last_digit(-95))


'''3. Write a function that takes a number and returns the sum of its digits.'''
def sum_of_digits(a):
    return sum(int(digit) for digit in str(a))
x = sum_of_digits(1234)
print(x)

'''4. Write a function that takes a number and returns the number with its digits reversed.'''
def num(a):
    return int(str(a)[::-1])
x = num(1234)
print(x)

'''5. Write a function that checks whether a number is a palindrome.'''
def is_palindrome(number):
    text = str(number)
    return text == text[::-1]

x = is_palindrome(1211)
print(x)
'''6. Write a function that takes a string and returns it in reverse order.'''
def is_reverse(text):
	return text[::-1]
x = is_reverse("shubham")
print(x)
'''7. Write a function that counts the vowels in a string.'''
def count_vowels(text):
	vowels = "aeiou"
	count = 0
	for char in text.lower():
		if char in vowels:
			count = count +  1
	return count
x = count_vowels("Welcome to my home")
print(x)


'''8. Write a function that checks whether a string contains only digits.'''

def check_string(text):
    if text == "":
        return False

    for char in text:
        if char < "0" or char > "9":
            return False

    return True


x = check_string("12344")
print(x)

'''9. Write a function that takes a sentence and returns the number of words in it.'''
def count_words(sentence):
    words = sentence.split()
    return len(words)
x = count_words("my name is shubham kutade")
print(x)
'''10. Write a function that takes a list and returns its smallest value.'''
def smallest_value(list):
    return min(list)
x = smallest_value([23, 54, 69, 34, 56])
print(x)
'''11. Write a function that takes a list and returns the sum of its positive numbers.'''
def sum_of_positives(numbers):
    total = 0
    for num in numbers:
        if num > 0:
            total += num
    return total
x = sum_of_positives([12,-4,-6,45,-32,34])
print(x)
'''12. Write a function that counts how many times a given value appears in a list.'''
def count_values(list, value):
    return list.count(value)
x = count_values([45, 62,73, 56, 33, 52, 56], 56)
print(x)
	
'''13. Write a function that returns a new list containing only the even numbers from a given list.'''
def even_numbers(list):
    return [x for x in list if x % 2 == 0]
x = even_numbers([11, 52, 22, 44, 25, 66])
print(x)
'''14. Write a function that takes a list of names and returns the longest name.'''
def longest_name(names):
    longest = names[0]
    for name in names:
        if len(name) > len(longest):
            longest = name
    return longest

x = longest_name(["Dipak", "shubham", "Abhi","Mani"])
print(x) 
'''15. Write a function that converts a temperature from Celsius to Fahrenheit.'''
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
x = celsius_to_fahrenheit(110)
print(x)
'''16. Write a function that calculates the area of a circle using its radius.'''
def circle_area(radius):
    area = 3.14 * radius *radius
    return area
x = circle_area(20)
print(x)
'''17. Write a function that calculates the final price after applying a discount percentage.'''
def final_price(base_price, discount):
    price = base_price - (base_price * discount / 100)
    return price
x = final_price(230, 10)
print(x)

	
'''18. Write a function that takes a number and returns its multiplication table up to 10.'''
def multiplication_table(number):
    table = []
    for i in range(1, 11):
        table.append(number * i)
    return table
x = multiplication_table(5)
print(x) 

'''19. Write a function that checks whether a number is prime.'''
def is_prime(number):
    if number <= 1:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True
x = is_prime(70)  
'''20. Create a library fine calculator using functions:
    - One function calculates the fine based on days late.
    - One function displays the fine details.
    - Call both functions for a sample book return.'''