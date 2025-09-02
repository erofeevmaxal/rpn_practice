def rpn_read(s: list) -> int:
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
#print(rpn_read([1, 2, '+', 3, '*', 4, '-']))
def priority(s: chr) -> int:
    if s in '+-':
        return 2
    elif s in '*/':
        return 1
    elif s == '(':
        return 3
    else:
        return None
def rpn_make(s: str) -> list:
    stack = []
    output = []
    # */ - 1 priority, +- - 2 priority
    prevnum = False
    for i in s:
        if i not in '0123456789':
            prevnum = False
        if i in '0123456789':
            if not prevnum: 
                output.append(int(i))
            else:
                output[-1] = output[-1]*10 + int(i)
            prevnum = True
        elif i == '(':
            stack.append('(')
        elif i in '+-*/':
            while len(stack) > 0 and priority(stack[-1]) <= priority(i):
                output.append(stack.pop())
            stack.append(i)
        elif i == ')':
            while stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()
    while len(stack) != 0:
        output.append(stack.pop())
    return output
                
#print(rpn_read(rpn_make('((1 + 2) * (7 - 3) - 1)*5 + 3')))
s = input('print arithmetic expression using only numbers, ()+-*/ \n')
print('result: ', rpn_read(rpn_make(s)))