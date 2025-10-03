def optimization_example():
    from sympy import Symbol, diff, solve
    x = Symbol('x')
    f = -x**2 + 4*x + 1
    df = diff(f, x)
    critical_points = solve(df, x)
    print(f"Critical point(s) of -x²+4x+1: {critical_points}")

if __name__ == "__main__":
    optimization_example()
