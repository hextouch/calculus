def limit_example():
    from sympy import Symbol, limit
    x = Symbol('x')
    expr = (x**2 - 1)/(x - 1)
    lim = limit(expr, x, 1)
    print(f"limₓ→1 (x²-1)/(x-1) = {lim}")

if __name__ == "__main__":
    limit_example()
