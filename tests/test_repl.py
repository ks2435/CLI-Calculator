from calculator.repl import process_line, run_repl


def test_help():
    res = process_line("help")
    assert "Commands:" in res.message
    assert res.should_exit is False


def test_quit():
    res = process_line("quit")
    assert res.should_exit is True
    assert "Exiting" in res.message


def test_empty_input():
    res = process_line("   ")
    assert "Please enter a command" in res.message


def test_unknown_operation():
    res = process_line("pow 2 3")
    assert "Unknown operation" in res.message


def test_bad_format():
    res = process_line("add 2")
    assert "Format:" in res.message


def test_bad_numbers():
    res = process_line("add two 3")
    assert "valid numbers" in res.message


def test_add_alias_plus_integer_format():
    res = process_line("+ 2 3")
    assert res.message == "Result: 5"
    
def test_repl_non_integer_result_format():
    res = process_line("add 2 2.5")
    assert res.message == "Result: 4.5"


def test_divide_by_zero_message():
    res = process_line("div 10 0")
    assert "Cannot divide by zero" in res.message

def test_repl_blank_input_message():
    res = process_line("")
    assert "Please enter a command" in res.message

def test_run_repl_happy_path(capsys):
    inputs = iter(["add 2 3", "quit"])

    def fake_input(_prompt: str) -> str:
        return next(inputs)

    run_repl(input_fn=fake_input)

    out = capsys.readouterr().out
    assert "CLI Calculator" in out
    assert "Result: 5" in out
    assert "Exiting" in out