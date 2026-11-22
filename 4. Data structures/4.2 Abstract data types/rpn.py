def evaluate_rpn(tokens):
    stack = []
    for token in tokens:
        if token == '+' or token == '-' or token == '*' or token == '/':
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            else:
                stack.append(a / b)
        else:
            stack.append(token)
    return stack.pop()


