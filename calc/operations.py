def _to_number(x: str) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        raise ValueError("Input must be a number")

def add(a: str, b: str) -> float:
    return _to_number(a) + _to_number(b)

def sub(a: str, b: str) -> float:
    return _to_number(a) - _to_number(b)

def mul(a: str, b: str) -> float:
    return _to_number(a) * _to_number(b)

def div(a: str, b: str) -> float:
    denominator = _to_number(b)
    if denominator == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return _to_number(a) / denominator
