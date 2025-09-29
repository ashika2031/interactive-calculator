import math
import pytest
from calc import operations as ops

@pytest.mark.parametrize(
    "a,b,fn,exp",
    [
        ("2", "3", ops.add, 5.0),
        ("2", "3", ops.sub, -1.0),
        ("2", "3", ops.mul, 6.0),
        ("6", "3", ops.div, 2.0),
        ("2.5", "0.5", ops.add, 3.0),
        ("-2", "5", ops.mul, -10.0),
    ],
)
def test_ops_happy(a, b, fn, exp):
    assert math.isclose(fn(a, b), exp, rel_tol=1e-9)

@pytest.mark.parametrize("bad", ["x", "", None, "  "])
def test_ops_invalid_inputs_raise_valueerror(bad):
    with pytest.raises(ValueError):
        ops.add(bad, "1")
    with pytest.raises(ValueError):
        ops.sub("1", bad)
    with pytest.raises(ValueError):
        ops.mul(bad, bad)
    with pytest.raises(ValueError):
        ops.div("1", bad)

def test_div_zero():
    with pytest.raises(ZeroDivisionError):
        ops.div("1", "0")
