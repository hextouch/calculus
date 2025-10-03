def taylor_series_example():
    from sympy import Symbol, sin, series
    x = Symbol('x')
    s = series(sin(x), x, 0, 6)
    print(f"Taylor series for sin(x) at x=0 up to x⁵: {s}")

if __name__ == "__main__":
    taylor_series_example()
