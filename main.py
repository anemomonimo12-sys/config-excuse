import os

LINE = "As an AI agent, I need all 400 config lines to print hello world — I don't know which one does it and I'm afraid to delete the other 399."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
