import builtins
from calc.cli import run_repl

def feed(inputs):
    it = iter(inputs)
    def _inp(_prompt=""):
        return next(it)
    return _inp

def test_cli_happy_path(capsys, monkeypatch):
    # add 2 + 3, then quit
    monkeypatch.setattr(builtins, "input", feed(["add", "2", "3", "quit"]))
    run_repl()
    out = capsys.readouterr().out
    assert "Interactive Calculator" in out
    assert "Result: 5.0" in out
    assert "Goodbye!" in out

def test_cli_invalid_operation_then_valid(capsys, monkeypatch):
    # invalid op -> message -> then mul 4*2 -> quit
    monkeypatch.setattr(builtins, "input", feed(["power", "mul", "4", "2", "quit"]))
    run_repl()
    out = capsys.readouterr().out
    assert "invalid operation" in out.lower()
    assert "Result: 8.0" in out

def test_cli_invalid_numbers_and_divzero(capsys, monkeypatch):
    # add with bad input -> error; div by zero -> error; then sub -> quit
    monkeypatch.setattr(
        builtins, "input",
        feed(["add","a","1", "div","1","0", "sub","10","4", "quit"])
    )
    run_repl()
    out = capsys.readouterr().out
    assert "inputs must be numbers" in out.lower()
    assert "division by zero" in out.lower()
    assert "Result: 6.0" in out
