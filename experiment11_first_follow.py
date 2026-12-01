def add_value(values, value):
    if value not in values:
        values += [value]
        return True
    return False


n = int(input("Enter number of productions: "))

grammar = {}
first = {}
follow = {}

start = ""

# Read grammar
for i in range(n):
    rule = input()

    left = rule[0]
    right = rule[3:]

    if i == 0:
        start = left

    if left not in grammar:
        grammar[left] = []
        first[left] = []
        follow[left] = []

    production = ""

    for ch in right:
        if ch == "|":
            grammar[left] += [production]
            production = ""
        else:
            production += ch

    grammar[left] += [production]


# Calculate FIRST
changed = True

while changed:
    changed = False

    for left in grammar:
        for production in grammar[left]:

            nullable = True

            for ch in production:

                if ch not in grammar:
                    if ch != "#":
                        if add_value(first[left], ch):
                            changed = True

                        nullable = False
                    break

                for value in first[ch]:
                    if value != "#":
                        if add_value(first[left], value):
                            changed = True

                if "#" not in first[ch]:
                    nullable = False
                    break

            if nullable:
                if add_value(first[left], "#"):
                    changed = True


# Calculate FOLLOW
follow[start] += ["$"]

changed = True

while changed:
    changed = False

    for left in grammar:
        for production in grammar[left]:

            trailer = follow[left][:]

            for ch in production[::-1]:

                if ch in grammar:

                    for value in trailer:
                        if add_value(follow[ch], value):
                            changed = True

                    if "#" not in first[ch]:
                        trailer = []

                    for value in first[ch]:
                        if value != "#":
                            add_value(trailer, value)

                elif ch != "#":
                    trailer = [ch]


# Display FIRST
print("\nFIRST:")

for ch in first:
    print("FIRST(" + ch + ") =", first[ch])


# Display FOLLOW
print("\nFOLLOW:")

for ch in follow:
    print("FOLLOW(" + ch + ") =", follow[ch])