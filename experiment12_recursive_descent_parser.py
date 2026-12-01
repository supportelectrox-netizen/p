SUCCESS = True
FAILED = False

cursor = 0
string = ""


def current():
    if cursor < len(string):
        return string[cursor:]
    return ""


def E():
    print(f"{current():<16} E -> T E'")

    if T():
        return Edash()
    return FAILED


def Edash():
    global cursor

    if cursor < len(string) and string[cursor] == '+':
        print(f"{current():<16} E' -> + T E'")
        cursor += 1

        if T():
            return Edash()
        return FAILED

    print(f"{current():<16} E' -> ε")
    return SUCCESS


def T():
    print(f"{current():<16} T -> F T'")

    if F():
        return Tdash()
    return FAILED


def Tdash():
    global cursor

    if cursor < len(string) and string[cursor] == '*':
        print(f"{current():<16} T' -> * F T'")
        cursor += 1

        if F():
            return Tdash()
        return FAILED

    print(f"{current():<16} T' -> ε")
    return SUCCESS


def F():
    global cursor

    if cursor < len(string) and string[cursor] == '(':
        print(f"{current():<16} F -> ( E )")
        cursor += 1

        if E():
            if cursor < len(string) and string[cursor] == ')':
                cursor += 1
                return SUCCESS
            return FAILED

        return FAILED

    elif cursor < len(string) and string[cursor] == 'i':
        print(f"{current():<16} F -> i")
        cursor += 1
        return SUCCESS

    return FAILED


string = input("Enter the string: ")
cursor = 0

print("\nInput           Action")
print("--------------------------------")

if E() and cursor == len(string):
    print("--------------------------------")
    print("String is successfully parsed")
else:
    print("--------------------------------")
    print("Error in parsing String")