
########################################################
# Task A9_T6
# Developer Shokooh Mohammadi
# Date 2026-11-28
########################################################

from builtins import open


def saveLines(lines):

    filename = input("Insert filename: ")

    with open(filename, "w", encoding="UTF-8") as file:
        file.writelines(lines)


def main():

    print("Program starting.")

    lines = []

    try:
        while True:
            print("Options:")
            print("1 - Insert line")
            print("2 - Save lines")
            print("0 - Exit")

            choice = input("Your choice: ")

            if choice == "1":
                text = input("Insert text: ")
                lines.append(text + "\n")
                print()

            elif choice == "2":
                saveLines(lines)

            elif choice == "0":
                break

            else:
                print("Unknown option!")
                print()

    except KeyboardInterrupt:

        if len(lines) == 0:
            print("Closing suddenly.")

        else:
            print("Keyboard interrupt and unsaved progress!")

            answer = input("Save before quit(y/n)?: ")

            if answer.lower() == "y":
                saveLines(lines)

    print("Program ending.")


if __name__ == "__main__":
    main()
