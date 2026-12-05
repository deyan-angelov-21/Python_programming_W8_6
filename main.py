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
            print("Insert square")
            left = int(input("- Left edge position: "))
            top = int(input("- Top edge position: "))
            sideLength = int(input("- Side length: "))
            color = input("- Fill color: ")
            strokeColor = input("- Stroke color: ")
            drawSquare(Dwg, left, top, sideLength, color, strokeColor)
        elif choice == "2":
            print("Insert circle")
            centerX = int(input("- Center X coord: "))
            centerY = int(input("- Center Y coord: "))
            radius = int(input("- Radius: "))
            color = input("- Fill color: ")
            stroke = input("- Stroke color: ")
            drawCircle(Dwg, centerX, centerY, radius, color, stroke)
        elif choice == "3":
            filename = input("Insert filename: ")
            print(f'Saving file to "{filename}"')
            confirm = input("Proceed (y/n)?: ")
            if confirm.lower() == "y":
                saveSvg(Dwg, filename)
                print("Vector saved successfully!")
        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
        print()
    print()
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()
