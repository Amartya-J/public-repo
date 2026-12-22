def calculate(a, b, operator):
    if operator == '+':
        return a + b
    if operator == '-':
        return a - b
    if operator == '*':
        return a * b
    if operator == '/':
        return a / b
    raise ValueError('Unknown operator')


if __name__ == '__main__':
    try:
        a = float(input('First number: '))
        operator = input('Operator (+, -, *, /): ')
        b = float(input('Second number: '))
        print(calculate(a, b, operator))
    except (ValueError, ZeroDivisionError) as error:
        print(f'Error: {error}')
