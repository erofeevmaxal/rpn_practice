def rpn_read(s):
    stack = []
    for i in s:
        if type(i) == type(1):
            stack.append(i)
        elif i in '+-*/':
            b = stack.pop()
            a = stack.pop()
            match i:
                case '+':
                    c = a + b
                case '-':
                    c = a - b
                case '*':
                    c = a * b
                case '/':
                    c = a / b
            stack.append(c)
    return stack.pop()       
print(rpn_read([1, 2, '+', 3, '*', 4, '-']))
                                                     