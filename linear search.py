numbers = []

for i in range(15):
    value = int(input("Enter a number: "))
    numbers.append(value)
target = int(input("Enter the number to search: "))
found = False

for i in range(15):
    if numbers[i] == target:
        print("Number found at position", i)
        found = True
        break

if not found:
    print("Number not found")
    