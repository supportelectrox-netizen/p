constants = {}

n = int(input("Enter number of statements: "))
print("Enter statements:")

statements = []

for i in range(n):
    statements += [input()]

print("\nAfter Constant Propagation:")

for line in statements:
    left = ""
    right = ""
    found = False

    # Separate left and right sides
    for ch in line:
        if ch == "=":
            found = True
        elif ch != " ":
            if found:
                right += ch
            else:
                left += ch

    result = ""
    word = ""

    # Replace variables with constant values
    for ch in right + " ":
        if ch not in "+-*/ ":
            word += ch
        else:
            if word in constants:
                result += constants[word]
            else:
                result += word

            if ch != " ":
                result += ch

            word = ""

    # Check whether result is a constant
    is_constant = True

    for ch in result:
        if not ('0' <= ch <= '9'):
            is_constant = False
            break

    if is_constant and result != "":
        constants[left] = result
    elif left in constants:
        del constants[left]

    print(left + " = " + result)