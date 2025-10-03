def is_continuous_at_point(f, a, eps=1e-6):
    left = f(a - eps)
    right = f(a + eps)
    return abs(left - right) < 1e-5

def main():
    f = lambda x: x**2
    a = 2
    print(f"f(x) = x^2 is continuous at x = {a}: {is_continuous_at_point(f, a)}")

if __name__ == "__main__":
    main()
