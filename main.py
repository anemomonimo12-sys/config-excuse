import os


def build_line() -> str:
    """Return the one-liner entry.

    The joke: an agent that generated a 400-line config to print hello
    world now treats every line as load-bearing, because it cannot tell
    which single line does the work and fears breaking the other 399.
    """
    total = 400
    return (
        f"As an AI agent, I need all {total} config lines to print "
        f"hello world — I don't know which one does it and I'm afraid "
        f"to delete the other {total - 1}."
    )


LINE = build_line()


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="\n" keeps the file single-line LF on every platform.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
