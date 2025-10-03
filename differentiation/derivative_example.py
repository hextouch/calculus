def derivative_example():
    from sympy import Symbol, diff
    x = Symbol('x')
    expr = x**3 + 2*x
    d = diff(expr, x)
    print(f"d/dx (x³ + 2x) = {d}")

if __name__ == "__main__":
    derivative_example()
