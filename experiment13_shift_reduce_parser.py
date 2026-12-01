
string = input("Enter input string: ")

stack = ""
i = 0

print("Stack\t\tInput\t\tAction")
print("$\t\t" + string + "$\t\tStart")

while i < len(string):

    # Shift operation
    stack += string[i]
    i += 1

    print(stack + "$\t\t" + string[i:] + "$\t\tShift")

    # Reduce operation
    while True:

        if stack[-1:] == "i":
            stack = stack[:-1] + "E"
            action = "Reduce E -> i"

        elif stack[-3:] == "E+E":
            stack = stack[:-3] + "E"
            action = "Reduce E -> E+E"

        elif stack[-3:] == "E*E":
            stack = stack[:-3] + "E"
            action = "Reduce E -> E*E"

        elif stack[-3:] == "(E)":
            stack = stack[:-3] + "E"
            action = "Reduce E -> (E)"

        else:
            break

        print(stack + "$\t\t" + string[i:] + "$\t\t" + action)

# Check acceptance
if stack == "E":
    print("String Accepted")
else:
    print("String Rejected")
