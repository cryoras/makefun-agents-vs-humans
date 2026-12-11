import os


# Name the winner and deadline before making the argument.
# A five-minute chore gives everyday usefulness a concrete scale.
# Team wages explain why agents can serve needs with tiny markets.
ENTRY = "By the end of 2027, AI agents will ship better everyday apps: your five-minute chore won't have to pay a human team's wages."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
