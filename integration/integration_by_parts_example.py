def integration_by_parts_example():
    from sympy import Symbol, integrate
    x = Symbol('x')
    from sympy import log
    result = integrate(x*log(x), x)
    print(f"∫x·ln(x) dx = {result}")

if __name__ == "__main__":
    integration_by_parts_example()
