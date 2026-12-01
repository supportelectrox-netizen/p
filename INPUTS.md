# Python experiment inputs

Run a program from this folder, then paste its matching input. Programs 10,
12, 13, and 16 read one expression/assignment line. Programs 14 and 15 read
source code through the line `END`.

## 1. `experiment1_lexer.py`

Run it, type or paste a line, and press Enter. That line's tokens appear
immediately; continue with the next line.

```text
total_1 = 12.5;
sum = value1 + 20;
```

## 2. `experiment2_nfa_recognizer.py`

Enter one token per line:

```text
name_1
45
6.25
<=
&
```

## 3. `experiment3_dfa_recognizer.py`

Enter one token per line:

```text
name_1
45
6.25
<=
&
```

## 6. `experiment6_epsilon_closure.py`

```text
3 1
a
4
0 eps 1
1 eps 0
1 eps 2
2 a 2
0 1 2
```

## 7. `experiment7_remove_epsilon.py`

```text
3 1
a
4
0 eps 1
1 eps 0
1 eps 2
2 a 2
0 1 2
```

## 8. `experiment8_nfa_to_dfa.py`

This NFA has no `eps` transitions.

```text
3 2
a b
4
0 a 0
0 a 1
1 b 2
2 a 2
0 1 2
```

## 9. `experiment9_minimize_dfa.py`

```text
5 2
a b
0 2
2 3
1 2
1 2
3 3
3 3
4 4
```

## 10. `experiment10_operator_precedence_parser.py`

```text
a + b * (c - 2)
```

## 11. `experiment11_first_follow.py`

Enter each production on its own line. Separate grammar symbols with spaces;
write epsilon as `eps`. In an interactive terminal, press Enter on an empty
line after the last production. With input redirection, end-of-file finishes
the grammar automatically.

```text
E -> T E1
E1 -> + T E1 | eps
T -> F T1
T1 -> * F T1 | eps
F -> ( E ) | id
```

## 12. `experiment12_recursive_descent_parser.py`

```text
a + b * (c - 2)
```

## 13. `experiment13_shift_reduce_parser.py`

```text
a + b * (c - 2)
```

## 14. `experiment14_loop_unrolling.py`

The program accepts one top-level `for` loop using constant integer `range()`
bounds. Finish the source with the marker `END`.

```text
total = 0
for i in range(1, 4):
    total = total + i
print(total)
END
```

## 15. `experiment15_constant_propagation.py`

Supported input is a sequence of simple assignments and optional `print(...)`
statements. Finish the source with `END`.

```text
x = 10
y = x + 2
x = 3
print(y)
END
```

## 16. `experiment16_intermediate_code.py`

```text
result = a + b * (c - 2)
```

## Automata programs (6–9)

These programs need the complete automaton before they can calculate the
result. In PyCharm, run `experiment6_epsilon_closure.py` or
`experiment7_remove_epsilon.py`, paste its input block, and press Enter after
the final line. It starts calculating as soon as it has read all the required
values.

In Git Bash, you can save the matching input block as `input.txt` in this
folder, then use input redirection:

```bash
python experiment6_epsilon_closure.py < input.txt
```

Replace the filename with `experiment7_remove_epsilon.py`,
`experiment8_nfa_to_dfa.py`, or `experiment9_minimize_dfa.py` as needed.
Redirection sends an end-of-file automatically, so you do not need to press
Ctrl+D or Ctrl+Z.

The same redirection works for experiments 10–16. Save the relevant block in
`input.txt` and run, for example, `python experiment11_first_follow.py <
input.txt`.
