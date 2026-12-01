n = int(input("Enter number of states: "))

epsilon = []

# Input epsilon transitions
for i in range(n):
    states = []

    k = int(input(f"Number of epsilon transitions from q{i}: "))

    for j in range(k):
        s = int(input("Enter state: "))
        states += [s]

    epsilon += [states]

# Find epsilon closure
for i in range(n):
    visited = [i]

    for state in visited:
        for s in epsilon[state]:
            if s not in visited:
                visited += [s]

    print(f"Epsilon closure of q{i}:", visited)