n = int(input("Enter number of states: "))
m = int(input("Enter number of symbols: "))

transition = []

print("Enter transition table:")
for i in range(n):
    row = []
    for j in range(m):
        row += [int(input(f"q{i}, symbol {j}: "))]
    transition += [row]

start = int(input("Enter start state: "))

final = []
k = int(input("Enter number of final states: "))

for i in range(k):
    final += [int(input("Enter final state: "))]

# Find reachable states
reachable = [start]

for state in reachable:
    for j in range(m):
        next_state = transition[state][j]

        if next_state not in reachable:
            reachable += [next_state]

# Separate final and non-final states
group = [-1] * n

for state in reachable:
    if state in final:
        group[state] = 1
    else:
        group[state] = 0

# Minimize DFA
while True:
    new_group = [-1] * n
    patterns = []

    for state in reachable:
        pattern = [group[state]]

        for j in range(m):
            pattern += [group[transition[state][j]]]

        index = 0

        while index < len(patterns):
            if patterns[index] == pattern:
                break
            index += 1

        if index == len(patterns):
            patterns += [pattern]

        new_group[state] = index

    if new_group == group:
        break

    group = new_group

# Print minimized DFA
print("\nMinimized DFA:")
print("State\tSymbols")

printed = []

for state in reachable:
    g = group[state]

    if g not in printed:
        printed += [g]

        print("q" + str(g), end="\t")

        for j in range(m):
            print("q" + str(group[transition[state][j]]),
                  end="\t")

        print()

print("Start state: q" + str(group[start]))

print("Final states:", end=" ")

printed = []

for state in final:
    if state in reachable and group[state] not in printed:
        printed += [group[state]]
        print("q" + str(group[state]), end=" ")



# Enter number of states: 4
# Enter number of symbols: 2
# Enter transition table:
# q0, symbol 0: 1
# q0, symbol 1: 2
# q1, symbol 0: 1
# q1, symbol 1: 3
# q2, symbol 0: 1
# q2, symbol 1: 3
# q3, symbol 0: 3
# q3, symbol 1: 3
# Enter start state: 0
# Enter number of final states: 1
# Enter final state: 3