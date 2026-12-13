def greet(name: str) -> str:
    return f"Привет, {name}!"

def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Факториал определён только для неотрицательных чисел")
    if n == 0:
        return 1
    return n * factorial(n - 1)

def main():
    print(greet("мир"))
    print("Факториал 5 равен:", factorial(5))
    print("Факториал 0 равен:", factorial(0))

if __name__ == "__main__":
    main()