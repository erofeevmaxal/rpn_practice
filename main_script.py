def rpn_read(s):
    stack = []
    for i in s:
        if type(i) == type(1):
            stack.push(i)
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
            stack.push(c)
    return stack.pop()       
                                                     