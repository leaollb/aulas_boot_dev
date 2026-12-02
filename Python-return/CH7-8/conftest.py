
import builtins

# Save the original Python print function
_original_print = builtins.print

# ANSI colors
RESET = "\033[0m"
CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
GREY = "\033[90m"
MAGENTA = "\033[95m"


def colored_print(*args, **kwargs):
    """Automatically color Boot.dev test output."""

    sep = kwargs.get("sep", " ")
    message = sep.join(str(arg) for arg in args)

    # Detect the context of the printed message
    stripped = message.lstrip()

    if stripped.startswith("Inputs:"):
        color = MAGENTA
    elif stripped.startswith("Expected:"):
        color = BLUE
    elif stripped.startswith("Actual:"):
        color = YELLOW
    elif stripped.startswith("---") or stripped.startswith("---"):
        color = GREY
    else:
        color = None

    if color:
        message = f"{color}{message}{RESET}"

    _original_print(message, **kwargs)


def pytest_configure(config):
    """Activate colored printing when pytest starts."""
    builtins.print = colored_print


def pytest_unconfigure(config):
    """Restore normal printing when pytest finishes."""
    builtins.print = _original_print

