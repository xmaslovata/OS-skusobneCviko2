# postfix.py

def eval_expr(s):
    stack = []

    for word in s.split():
        if word in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()

            if word == "+":
                result = a + b
            elif word == "-":
                result = a - b
            elif word == "*":
                result = a * b
            else:
                result = int(a / b)

            stack.append(result)
        else:
            stack.append(int(word))

    return stack.pop()