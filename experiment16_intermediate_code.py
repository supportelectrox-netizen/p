expression = input("Enter expression: ")

left = ""
right = ""
found = False

# Separate left and right sides
for ch in expression:
    if ch == "=":
        found = True
    elif ch != " ":
        if found:
            right += ch
        else:
            left += ch

tokens = []
word = ""

# Separate operands and operators
for ch in right + " ":
    if ch in "+-*/ ":
        if word != "":
            tokens += [word]
            word = ""

        if ch != " ":
            tokens += [ch]
    else:
        word += ch

temp = 1

# Generate intermediate code
for operators in ["*/", "+-"]:
    i = 0

    while i < len(tokens):
        if tokens[i] in operators:
            t = "t" + str(temp)

            print(t, "=", tokens[i-1],
                  tokens[i], tokens[i+1])

            tokens = tokens[:i-1] + [t] + tokens[i+2:]

            temp += 1
            i = 0
        else:
            i += 1

print(left, "=", tokens[0])