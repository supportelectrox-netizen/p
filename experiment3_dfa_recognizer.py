OPERATOR_TRANSITIONS = {
    "start": {
        "+": "accept", "-": "accept", "*": "accept", "/": "accept",
        "=": "equal", "!": "not", "<": "less", ">": "greater",
        "&": "and", "|": "or",
    },
    "accept": {},
    "equal": {"=": "accept"},
    "not": {"=": "accept"},
    "less": {"=": "accept"},
    "greater": {"=": "accept"},
    "and": {"&": "accept"},
    "or": {"|": "accept"},
}
ACCEPTING_STATES = {"accept", "equal", "not", "less", "greater"}


def dfa_identifier(text):
    state = 0
    for char in text:
        if state == 0:
            if char.isascii() and char.isalpha():
                state = 1
            else:
                return False
        else:
            if (char.isascii() and char.isalnum()) or char == "_":
                state = 1
            else:
                return False
    return state == 1


def dfa_constant(text):
    state = "start"
    for char in text:
        digit = char.isascii() and char.isdigit()
        if state == "start":
            if digit:
                state = "integer"
            else:
                return False
        elif state == "integer":
            if digit:
                state = "integer"
            elif char == ".":
                state = "dot"
            else:
                return False
        elif state == "dot":
            if digit:
                state = "fraction"
            else:
                return False
        else:
            if not digit:
                return False
    return state in ("integer", "fraction")


def dfa_operator(text):
    state = "start"
    for char in text:
        if char not in OPERATOR_TRANSITIONS[state]:
            return False
        state = OPERATOR_TRANSITIONS[state][char]
    return state in ACCEPTING_STATES


def main() -> None:
    print("Enter one token per line (Ctrl+Z, then Enter, to finish):")
    try:
        while True:
            token = input().strip()
            if not token:
                continue
            if dfa_identifier(token):
                kind = "IDENTIFIER"
            elif dfa_constant(token):
                kind = "CONSTANT"
            elif dfa_operator(token):
                kind = "OPERATOR"
            else:
                kind = "NOT RECOGNIZED"
            print(f"{token}: {kind}")
    except EOFError:
        pass


if __name__ == "__main__":
    main()
