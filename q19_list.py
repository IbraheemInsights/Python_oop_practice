numbers = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter index number: "))
    print(f"Element at index {index}: {numbers[index]}")
except IndexError:
    print("Error: Index out of range! List only has 5 elements (0-4)")
except ValueError:
    print("Error: Invalid input! Please enter a number only.")