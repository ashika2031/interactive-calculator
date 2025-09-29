from . import operations as ops

VALID_OPS = {"add": ops.add, "sub": ops.sub, "mul": ops.mul, "div": ops.div}

BANNER = (
    "Interactive Calculator\n"
    "Type one of: add, sub, mul, div, or 'quit' to exit.\n"
)

def prompt(text: str) -> str:
    return input(text)

def run_repl() -> None:
    print(BANNER)
    while True:
        op = prompt("Operation (add/sub/mul/div or quit): ").strip().lower()
        if op == "quit":
            print("Goodbye!")
            break
        if op not in VALID_OPS:
            print("Error: invalid operation. Choose add, sub, mul, or div.")
            continue

        a = prompt("Enter first number: ").strip()
        b = prompt("Enter second number: ").strip()

        try:
            result = VALID_OPS[op](a, b)
        except ValueError:
            print("Error: inputs must be numbers.")
            continue
        except ZeroDivisionError:
            print("Error: division by zero.")
            continue

        print(f"Result: {result}")
