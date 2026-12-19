# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 2
# Question Number: 2.2

operations = 0


def fibonacci(n, a=0, b=1):
    if n == 0:
        return []
    return [a] + fibonacci(n - 1, b, a + b)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(values, index=0):
    if index == len(values):
        return 0
    return values[index] + recursive_sum(values, index + 1)


def binary_search(values, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if values[mid] > target:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)


def pipeline(values, discount=0.10):
    clean = list(filter(lambda n: n >= 0, values))
    evens = list(filter(lambda n: n % 2 == 0, clean))
    squared = list(map(lambda n: n ** 2, evens))
    discounted = list(map(lambda n: round(n * (1 - discount), 2), clean))
    print("After removing negatives:", clean)
    print("Even values:", evens)
    print("Squared evens:", squared)
    print("Discounted values:", discounted)


def register_operation():
    global operations
    local_increment = 1
    operations += local_increment


def read_list():
    values = list(map(int, input("Enter integers separated by spaces: ").split()))
    if len(values) > 500:
        raise ValueError("Use at most 500 values for this exercise.")
    return values


def main():
    while True:
        print("\n1. Fibonacci  2. Factorial  3. Recursive sum")
        print("4. Binary search  5. Data pipeline  6. Operation count  0. Exit")
        choice = input("Choice: ")
        if choice == "0":
            break
        if choice == "6":
            print("Total successful operations:", operations)
            continue
        try:
            if choice in ("1", "2"):
                n = int(input("Enter N (0-100): "))
                if not 0 <= n <= 100:
                    raise ValueError("N must be between 0 and 100.")
                print(fibonacci(n) if choice == "1" else factorial(n))
            elif choice == "3":
                print("Sum:", recursive_sum(read_list()))
            elif choice == "4":
                values = sorted(read_list())
                target = int(input("Target: "))
                print("Sorted list:", values)
                print("Index (-1 means not found):",
                      binary_search(values, target, 0, len(values) - 1))
            elif choice == "5":
                pipeline(values=read_list(), discount=0.10)
            else:
                print("Invalid choice.")
                continue
            register_operation()
        except (ValueError, OverflowError) as error:
            print("Error:", error)
    print("Final operation count:", operations)


if __name__ == "__main__":
    main()
