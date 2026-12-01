n = int(input("Enter number of iterations: "))

print("Original Loop:")
i = 0

while i < n:
    print(i, end=" ")
    i += 1

print("\nUnrolled Loop:")
i = 0

while i + 1 < n:
    print(i, i + 1, end=" ")
    i += 2

if i < n:
    print(i)