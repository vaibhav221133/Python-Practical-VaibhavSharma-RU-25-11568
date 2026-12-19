# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 2
# Question Number: 2.3

import math


class NegativeSqrtError(Exception):
    pass


def calculate(op, a, b=None):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b
    if op == "^":
        return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(a)
    if op == "log":
        return math.log10(a)
    if op in ("sin", "cos", "tan"):
        radians = math.radians(a)
        if op == "tan" and math.isclose(math.cos(radians), 0, abs_tol=1e-12):
            raise ValueError("Tangent is undefined at this angle.")
        return {"sin": math.sin, "cos": math.cos, "tan": math.tan}[op](radians)
    raise ValueError("Unknown operation.")


def main():
    history = []
    binary = ("+", "-", "*", "/", "^")
    unary = ("sqrt", "log", "sin", "cos", "tan")
    while True:
        print("\nOperations: + - * / ^ sqrt log sin cos tan")
        print("log is base 10; angles are in degrees. h = history, q = quit")
        op = input("Operation: ").strip().lower()
        if op == "q":
            break
        if op == "h":
            for item in history:
                print(item)
            continue
        status = "FAILED"
        try:
            if op not in binary + unary:
                raise ValueError("Unknown operation.")
            a = float(input("First number: "))
            b = float(input("Second number: ")) if op in binary else None
            if not math.isfinite(a) or (b is not None and not math.isfinite(b)):
                raise ValueError("Enter finite numbers.")
            result = calculate(op, a, b)
            if not math.isfinite(result):
                raise OverflowError("Result is not finite.")
        except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as e:
            print(type(e).__name__ + ":", e)
        else:
            history.append({"operation": op, "a": a, "b": b, "result": result})
            print("Result:", result)
            status = "SUCCESS"
        finally:
            print("Audit status:", status)


if __name__ == "__main__":
    main()
