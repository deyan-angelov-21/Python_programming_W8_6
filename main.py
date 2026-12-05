from svgwrite import Drawing
from drawLib import drawSquare, drawCircle, saveSvg

def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")
    return None

def main() -> None:
    print("Program starting.")
    Dwg = Drawing()
    while True:
        showOptions()
        choice = input("Your choice: ")
        if choice == "1":
            drawSquare(Dwg)
        elif choice == "2":
            drawCircle(Dwg)
        elif choice == "3":
            saveSvg(Dwg)
            print()
        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
    print()
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()
