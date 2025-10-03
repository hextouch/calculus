def sequence_example():
    a = [1/(n+1) for n in range(10)]
    print(f"First 10 terms of aₙ=1/(n+1): {a}")

if __name__ == "__main__":
    sequence_example()
