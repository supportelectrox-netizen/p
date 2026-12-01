OPERATORS = (
    "+", "-", "*", "/", "=", "==", "!=", "<", "<=", ">", ">=",
    "&&", "||", "!",
)


def is_ascii_letter(char: str) -> bool:
    return char.isascii() and char.isalpha()


def is_ascii_digit(char: str) -> bool:
    return char.isascii() and char.isdigit()


def nfa_identifier(text: str) -> bool:
    state = 0
    for char in text:
        if state == 0 and is_ascii_letter(char):
            state = 1
        elif state == 1 and (is_ascii_letter(char) or is_ascii_digit(char)
                             or char == "_"):
            state = 1
        else:
            return False
    return state == 1


def nfa_constant(text: str) -> bool:
    state = "start"
    for char in text:
        if state == "start" and is_ascii_digit(char):
            state = "integer"
        elif state == "integer" and is_ascii_digit(char):
            state = "integer"
        elif state == "integer" and char == ".":
            state = "dot"
        elif state == "dot" and is_ascii_digit(char):
            state = "fraction"
        elif state == "fraction" and is_ascii_digit(char):
            state = "fraction"
        else:
            return False
    return state in ("integer", "fraction")


def nfa_operator(text: str) -> bool:
    active = set(range(len(OPERATORS)))
    for index, char in enumerate(text):
        active = {
            candidate for candidate in active
            if index < len(OPERATORS[candidate])
            and OPERATORS[candidate][index] == char
        }
    return any(len(OPERATORS[candidate]) == len(text) for candidate in active)


def main() -> None:
    print("Enter one token per line (Ctrl+Z, then Enter, to finish):")
    try:
        while True:
            token = input().strip()
            if not token:
                continue
            if nfa_identifier(token):
                kind = "IDENTIFIER"
            elif nfa_constant(token):
                kind = "CONSTANT"
            elif nfa_operator(token):
                kind = "OPERATOR"
            else:
                kind = "NOT RECOGNIZED"
            print(f"{token}: {kind}")
    except EOFError:
        pass


if __name__ == "__main__":
    main()
