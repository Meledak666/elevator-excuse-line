"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors."""

EXCUSE = (
    "I stopped between 12 and 13: the man in 12D has proposed to three "
    "different women inside me this year, and I needed a minute to process "
    "being the venue."
)


def excuse_line() -> str:
    return EXCUSE


def main() -> None:
    print(excuse_line())


if __name__ == "__main__":
    main()
