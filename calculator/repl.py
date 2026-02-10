from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict, Optional, Tuple

from calculator.operations import add, subtract, multiply, divide


@dataclass(frozen=True)
class CommandResult:
    message: str
    should_exit: bool = False


def parse_two_numbers(parts: list[str]) -> Tuple[Optional[float], Optional[float], Optional[str]]:
    """
    Returns (a, b, error_message). If parsing fails, a/b are None and error_message is set.
    """
    if len(parts) != 3:
        return None, None, "Format: <op> <num1> <num2>  (example: add 2 3)"

    try:
        a = float(parts[1])
        b = float(parts[2])
        return a, b, None
    except ValueError:
        return None, None, "Please enter valid numbers. Example: mul 2.5 4"


def get_operations() -> Dict[str, Callable[[float, float], float]]:
    # DRY: single source of truth for supported operations + aliases
    return {
        "add": add,
        "+": add,
        "sub": subtract,
        "subtract": subtract,
        "-": subtract,
        "mul": multiply,
        "multiply": multiply,
        "*": multiply,
        "div": divide,
        "divide": divide,
        "/": divide,
    }


def help_text() -> str:
    return (
        "Commands:\n"
        "  add 2 3        | sub 10 4      | mul 6 7      | div 8 2\n"
        "  + 2 3          | - 10 4        | * 6 7        | / 8 2\n"
        "Other:\n"
        "  help           Show this help\n"
        "  quit / exit    Exit the calculator\n"
    )


def process_line(line: str) -> CommandResult:
    line = line.strip()
    if not line:
        return CommandResult("Please enter a command (type 'help' for examples).")

    lower = line.lower()

    if lower in {"quit", "exit"}:
        return CommandResult("Exiting...", should_exit=True)

    if lower == "help":
        return CommandResult(help_text())

    parts = lower.split()
    op_key = parts[0]
    ops = get_operations()

    if op_key not in ops:
        return CommandResult("Unknown operation. Type 'help' to see supported commands.")

    a, b, err = parse_two_numbers(parts)
    if err:
        return CommandResult(err)

    try:
        result = ops[op_key](a, b)
        # Keep output clean (avoid 5.0 when user expects 5)
        if result.is_integer():
            return CommandResult(f"Result: {int(result)}")
        return CommandResult(f"Result: {result}")
    except ZeroDivisionError as e:
        return CommandResult(str(e))


def run_repl(input_fn=input, print_fn=print) -> None:
    print_fn("CLI Calculator (type 'help' for instructions, 'quit' to exit)")
    while True:
        line = input_fn("> ")
        outcome = process_line(line)
        print_fn(outcome.message)
        if outcome.should_exit:
            break
