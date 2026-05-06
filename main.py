num = int(input("Enter a number: "))

on = [i for i in range(1, num) if i % 2 != 0]
en = [i for i in range(1, num) if i % 2 == 0]

print("Odd numbers:", on)
print("Even numbers:", en)

fruits = ["apple", "banana", "mango", "orange", "grapes"]

updated_fruits = [fruit.capitalize() for fruit in fruits]

print("Original list:", fruits)
print("Updated list:", updated_fruits)