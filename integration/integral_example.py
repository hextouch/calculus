def integral_example():
    from sympy import Symbol, integrate
    x = Symbol('x')
    expr = x**2
    result = integrate(expr, (x, 0, 1))
    print(f"∫₀¹ x² dx = {result}")

if __name__ == "__main__":
    integral_example()
