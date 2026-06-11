# A simple script that counts even and odd numbers in a list

# Function 1: Count even 
def count_even(numbers):
    count = 0
    for num in numbers:  # loop
        if num % 2 == 0:
            count += 1
    return count

# Function 2: Count odd 
def count_odd(numbers):
    count = 0
    for num in numbers:  # loop
        if num % 2 != 0:
            count += 1
    return count

# A list 
number_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

evens = count_even(number_list)
odds = count_odd(number_list)

print("Number list:", number_list)
print("Even numbers:", evens)
print("Odd numbers:", odds)
