n = int(input("Enter number of states: "))
m = int(input("Enter number of symbols: "))

transition = []
epsilon = []

# Input normal transitions
for i in range(n):
    row = []

    for j in range(m):
        states = []
        k = int(input(f"Number of states from q{i} on symbol {j}: "))

        for x in range(k):
            states += [int(input("Enter state: "))]

        row += [states]

    transition += [row]

# Input epsilon transitions
for i in range(n):
    states = []
    k = int(input(f"Number of epsilon transitions from q{i}: "))

    for x in range(k):
        states += [int(input("Enter state: "))]

    epsilon += [states]

# Input final states
final = []
k = int(input("Enter number of final states: "))

for i in range(k):
    final += [int(input("Enter final state: "))]

# Find epsilon closure
closure = []

for i in range(n):
    visited = [i]

    for state in visited:
        for s in epsilon[state]:
            if s not in visited:
                visited += [s]

    closure += [visited]

# Generate NFA without epsilon
new_transition = []

for i in range(n):
    row = []

    for j in range(m):
        next_states = []

        for state in closure[i]:
            for s in transition[state][j]:
                for t in closure[s]:
                    if t not in next_states:
                        next_states += [t]

        row += [next_states]

    new_transition += [row]

# Find new final states
new_final = []

for i in range(n):
    for state in closure[i]:
        if state in final:
            new_final += [i]
            break

# Display result
print("\nNFA without epsilon transition:")

for i in range(n):
    for j in range(m):
        print(f"q{i}, symbol {j}:", new_transition[i][j])

print("Final states:", new_final)

# Enter number of states: 3
# Enter number of symbols: 1

# Number of states from q0 on symbol 0: 0
# Number of states from q1 on symbol 0: 1
# Enter state: 2
# Number of states from q2 on symbol 0: 0

# Number of epsilon transitions from q0: 1
# Enter state: 1
# Number of epsilon transitions from q1: 0
# Number of epsilon transitions from q2: 0

# Enter number of final states: 1
# Enter final state: 2