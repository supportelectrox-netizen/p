
n = int(input("Enter number of states: "))
m = int(input("Enter number of symbols: "))

transition = []

# Input NFA transition table
for i in range(n):
    row = []

    for j in range(m):
        states = []

        k = int(input(f"Number of next states for q{i}, symbol {j}: "))

        for x in range(k):
            states += [int(input("Enter next state: "))]

        row += [states]

    transition += [row]

start = int(input("Enter start state: "))

final = []
k = int(input("Enter number of final states: "))

for i in range(k):
    final += [int(input("Enter final state: "))]

# Convert NFA to DFA
dfa = [[start]]
dfa_transition = []

for current in dfa:
    row = []

    for j in range(m):
        next_states = []

        for state in current:
            for s in transition[state][j]:
                if s not in next_states:
                    next_states += [s]

        # Arrange states in order
        ordered = []

        for s in range(n):
            if s in next_states:
                ordered += [s]

        if ordered not in dfa:
            dfa += [ordered]

        row += [ordered]

    dfa_transition += [row]

# Display DFA transition table
print("\nDFA Transition Table:")

for i in range(len(dfa)):
    print(dfa[i], "->", dfa_transition[i])

# Display DFA final states
print("\nDFA Final States:")

for current in dfa:
    for state in current:
        if state in final:
            print(current)
            break



# Enter number of states: 2
# Enter number of symbols: 2

# Number of next states for q0, symbol 0: 2
# Enter next state: 0
# Enter next state: 1

# Number of next states for q0, symbol 1: 1
# Enter next state: 0

# Number of next states for q1, symbol 0: 0

# Number of next states for q1, symbol 1: 1
# Enter next state: 1

# Enter start state: 0
# Enter number of final states: 1
# Enter final state: 1