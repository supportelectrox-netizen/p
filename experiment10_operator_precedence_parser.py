
def precedence(op):
    if op == '+' or op == '-':
        return 1
    if op == '*' or op == '/':
        return 2
    return 0


def is_operand(ch):
    return ('a' <= ch <= 'z' or 'A' <= ch <= 'Z' or '0' <= ch <= '9' or ch == '_')


def parse(expression):
    stack = []
    operands = 0
    expect_operand = True
    i = 0

    while i < len(expression):
        ch = expression[i]

        if ch == ' ':
            i += 1
            continue

        if is_operand(ch):
            if not expect_operand:
                return False

            while i < len(expression):
                if not is_operand(expression[i]):
                    break
                i += 1

            operands += 1
            expect_operand = False
            continue

        elif ch == '(':
            if not expect_operand:
                return False

            stack = stack + [ch]

        elif ch == ')':
            if expect_operand:
                return False

            while stack and stack[-1] != '(':
                if operands < 2:
                    return False

                stack = stack[:-1]
                operands -= 1

            if not stack:
                return False

            stack = stack[:-1]

        elif ch in '+-*/':
            if expect_operand:
                return False

            while stack and stack[-1] != '(':
                if precedence(stack[-1]) >= precedence(ch):
                    if operands < 2:
                        return False

                    stack = stack[:-1]
                    operands -= 1
                else:
                    break

            stack = stack + [ch]
            expect_operand = True

        else:
            return False

        i += 1

    if expect_operand:
        return False

    while stack:
        if stack[-1] == '(' or operands < 2:
            return False

        stack = stack[:-1]
        operands -= 1

    return operands == 1


expression = input("Enter an expression: ")

if parse(expression):
    print("Expression Accepted")
else:
    print("Expression Rejected")
