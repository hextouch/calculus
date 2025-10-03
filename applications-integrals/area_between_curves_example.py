def area_between_curves_example():
    from sympy import Symbol, integrate
    x = Symbol('x')
    area = integrate((x**2 + 1) - x, (x, 0, 1))
    print(f"Area between y=x²+1 and y=x from x=0 to x=1: {area}")

if __name__ == "__main__":
    area_between_curves_example()
