
import os


def clear():
    os.system("cls" if os.name == "nt" else "clear")


# Colors
COLORS = {
    "r": "\033[91m",  # Red
    "g": "\033[92m",  # Green
    "y": "\033[93m",  # Yellow
    "b": "\033[94m",  # Blue
    "p": "\033[95m",  # Purple
    "c": "\033[96m",  # Cyan
}

RESET = "\033[0m"


def get_positive_int(prompt, minimum=1):
    while True:
        try:
            value = int(input(prompt))

            if value >= minimum:
                return value

            print("Must be at least", minimum)

        except ValueError:
            print("Please enter a valid number.")


def choose_color():
    print("\n========== COLORS ==========")

    print(COLORS["r"] + "R. Red" + RESET)
    print(COLORS["g"] + "G. Green" + RESET)
    print(COLORS["y"] + "Y. Yellow" + RESET)
    print(COLORS["b"] + "B. Blue" + RESET)
    print(COLORS["p"] + "P. Purple" + RESET)
    print(COLORS["c"] + "C. Cyan" + RESET)

    print("============================")

    while True:
        color = input("\nYour color: ").lower()

        if color in COLORS:
            return COLORS[color]

        print("Invalid color! Try again.")


def square(color):
    size = get_positive_int("Enter square size: ")

    for i in range(size):
        print(color + "* " * size + RESET)


def triangle(color):
    height = get_positive_int("Enter triangle height: ")

    for i in range(height):
        spaces = height - i - 1
        stars = 2 * i + 1

        print(color + " " * spaces + "*" * stars + RESET)


def rectangle(color):
    height = get_positive_int("Enter rectangle height: ")
    width = get_positive_int("Enter rectangle width: ")

    for i in range(height):
        print(color + "* " * width + RESET)


while True:
    clear()

    print("==========================")
    print("  GEOMETRY SHAPE DRAWER")
    print("==========================")

    print("\nS. Square")
    print("T. Isosceles Triangle")
    print("R. Rectangle")
    print("E. Exit")

    choice = input("\nChoose a shape: ").lower()

    if choice == "e":
        clear()
        print("Goodbye!")
        break

    clear()

    if choice in ["s", "t", "r"]:

        color = choose_color()
        clear()

        if choice == "s":
            square(color)

        elif choice == "t":
            triangle(color)

        elif choice == "r":
            rectangle(color)

    else:
        print("Invalid choice!")

    input("\nPress Enter to continue...")
