def chain_rule_example():
    from sympy import Symbol, diff, sin
    x = Symbol('x')
    expr = sin(x**2)
    d = diff(expr, x)
    print(f"d/dx sin(x²) = {d}")

if __name__ == "__main__":
    chain_rule_example()
