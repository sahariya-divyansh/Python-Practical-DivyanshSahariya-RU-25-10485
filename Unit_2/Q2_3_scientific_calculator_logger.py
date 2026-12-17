# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 2 - Python Collections, Modules & Functions
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when user tries to take square root of a negative number."""
    pass


history = []          # list of dicts with every successful calculation
stats = {"ok": 0, "failed": 0}


# ---------- operations ----------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b          # ZeroDivisionError is handled by the caller


def power(a, b):
    return math.pow(a, b)     # can raise OverflowError for huge values


def square_root(a):
    if a < 0:
        raise NegativeSqrtError(f"cannot find square root of negative number {a}")
    return math.sqrt(a)


def logarithm(a, base=10):
    if a <= 0:
        raise ValueError("log is defined only for positive numbers")
    return math.log(a, base)


def trig(func, degrees):
    rad = math.radians(degrees)
    if func == "sin":
        return math.sin(rad)
    elif func == "cos":
        return math.cos(rad)
    else:
        # tan is undefined at 90, 270 ...
        if math.isclose(math.cos(rad), 0, abs_tol=1e-12):
            raise ValueError(f"tan({degrees}) is undefined")
        return math.tan(rad)


def read_number(msg):
    return float(input(msg))      # ValueError if not a number


MENU = {
    "1": ("Addition", "+"),
    "2": ("Subtraction", "-"),
    "3": ("Multiplication", "*"),
    "4": ("Division", "/"),
    "5": ("Power", "^"),
    "6": ("Square root", "sqrt"),
    "7": ("Logarithm", "log"),
    "8": ("Sine", "sin"),
    "9": ("Cosine", "cos"),
    "10": ("Tangent", "tan"),
    "11": ("Show history", None),
    "0": ("Exit", None),
}


def calculate(choice):
    name, sym = MENU[choice]
    if choice in ("1", "2", "3", "4", "5"):
        a = read_number("Enter first number : ")
        b = read_number("Enter second number: ")
        funcs = {"1": add, "2": subtract, "3": multiply, "4": divide, "5": power}
        result = funcs[choice](a, b)
        expr = f"{a} {sym} {b}"
    elif choice == "6":
        a = read_number("Enter number: ")
        result = square_root(a)
        expr = f"sqrt({a})"
    elif choice == "7":
        a = read_number("Enter number: ")
        base_in = input("Base (press Enter for 10, 'e' for natural log): ").strip()
        if base_in == "":
            base = 10
        elif base_in.lower() == "e":
            base = math.e
        else:
            base = float(base_in)
        result = logarithm(a, base)
        expr = f"log({a}, base={'e' if base == math.e else base})"
    else:
        a = read_number("Enter angle in degrees: ")
        result = trig(sym, a)
        expr = f"{sym}({a} deg)"
    return expr, result


def main():
    print("====== SCIENTIFIC CALCULATOR ======")
    while True:
        print()
        for key, (name, _) in MENU.items():
            print(f"{key:>2}. {name}")
        choice = input("Select option: ").strip()

        if choice == "0":
            print("Exiting calculator.")
            break
        if choice == "11":
            if not history:
                print("No calculations yet.")
            for i, h in enumerate(history, 1):
                print(f"  {i}. {h['expression']} = {h['result']}")
            continue
        if choice not in MENU:
            print("Invalid option.")
            continue

        status = "FAILED"
        try:
            expr, result = calculate(choice)
        except ZeroDivisionError:
            print("Error: division by zero is not allowed.")
        except NegativeSqrtError as e:
            print("Error:", e)
        except OverflowError:
            print("Error: result is too large to calculate.")
        except ValueError as e:
            print("Error: invalid input ->", e)
        else:
            # runs only if there was no exception
            result = round(result, 6)
            history.append({"expression": expr, "result": result})
            print(f"Result: {expr} = {result}")
            status = "SUCCESS"
        finally:
            if status == "SUCCESS":
                stats["ok"] += 1
            else:
                stats["failed"] += 1
            print(f"[AUDIT] {MENU[choice][0]} -> {status} | "
                  f"successful: {stats['ok']}, failed: {stats['failed']}, "
                  f"history size: {len(history)}")


if __name__ == "__main__":
    main()
