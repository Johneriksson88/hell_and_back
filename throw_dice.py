import os
import random
import time


def clear():
    """Clear the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


# Dice ASCII art
DICE = {
    1: ["+-------+",
        "|       |",
        "|   o   |",
        "|       |",
        "+-------+"],

    2: ["+-------+",
        "| o     |",
        "|       |",
        "|     o |",
        "+-------+"],

    3: ["+-------+",
        "| o     |",
        "|   o   |",
        "|     o |",
        "+-------+"],

    4: ["+-------+",
        "| o   o |",
        "|       |",
        "| o   o |",
        "+-------+"],

    5: ["+-------+",
        "| o   o |",
        "|   o   |",
        "| o   o |",
        "+-------+"],

    6: ["+-------+",
        "| o   o |",
        "| o   o |",
        "| o   o |",
        "+-------+"]
}


def print_dice(n):
    """Render a single die face."""
    for line in DICE[n]:
        print(line)


def roll_dice(duration=1.5, delay=0.1):
    """
    Play the roll animation and return the final random value.

    Returns:
        int: The rolled number between 1 and 6 (inclusive).
    """
    start = time.time()
    while time.time() - start < duration:
        n = random.randint(1, 6)
        clear()
        print("Rolling...")
        print_dice(n)
        time.sleep(delay)

    result = random.randint(1, 6)
    clear()
    print("Final result:")
    print_dice(result)
    return result


if __name__ == "__main__":
    roll_dice()
