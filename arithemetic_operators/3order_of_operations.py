"""
Given the expression 10 + 10 * 10 - (10 / 10), predict the output on paper first, then verify by writing the
expression in Python.
"""
def check_expression():
    expression = 10 + 10 * 10 - (10 / 10)
    return expression

def main():
    expression = check_expression()
    print(expression)

main()