import sys


OPERATORS = ("==", "!=", "<=", ">=", "&&", "||", "+", "-", "*", "/",
             "=", "!", "<", ">")
DELIMITERS = "(){}[],;"


def tokenize(source):
    tokens = []
    i = 0

    while i < len(source):
        char = source[i]

        if char.isspace():
            i += 1
            continue

        if char.isascii() and char.isalpha():
            start = i
            i += 1
            while i < len(source):
                char = source[i]
                if not char.isascii() or not (char.isalnum() or char == "_"):
                    break
                i += 1
            tokens.append(("IDENTIFIER", source[start:i]))
            continue

        if char.isascii() and char.isdigit():
            start = i
            i += 1
            while i < len(source) and source[i].isascii() and source[i].isdigit():
                i += 1

            if (i + 1 < len(source) and source[i] == "."
                    and source[i + 1].isascii() and source[i + 1].isdigit()):
                i += 1
                while i < len(source) and source[i].isascii() and source[i].isdigit():
                    i += 1
            tokens.append(("CONSTANT", source[start:i]))
            continue

        operator_found = False
        for operator in OPERATORS:
            if source.startswith(operator, i):
                tokens.append(("OPERATOR", operator))
                i += len(operator)
                operator_found = True
                break

        if operator_found:
            continue

        if char in DELIMITERS:
            tokens.append(("DELIMITER", char))
        else:
            tokens.append(("INVALID", char))
        i += 1

    return tokens


def main() -> None:
    for line in sys.stdin:
        for kind, text in tokenize(line):
            print(f"{kind:<12} {text}", flush=True)


if __name__ == "__main__":
    main()
