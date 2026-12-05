from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle

def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")
    return None

def drawSquare(PDwg: Drawing) -> None:
    print("Insert square")
    x = int(input("- Left edge position: "))
    y = int(input("- Top edge position: "))
    length = int(input("- Side length: "))
    fill = input("- Fill color: ")
    stroke = input("- Stroke color: ")
    PDwg.add(Rect(insert=(x, y), size=(length, length), fill=fill, stroke=stroke))
    return None

def drawCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    x = int(input("- Center X coord: "))
    y = int(input("- Center Y coord: "))
    radius = int(input("- Radius: "))
    fill = input("- Fill color: ")
    stroke = input("- Stroke color: ")
    PDwg.add(Circle(center=(x, y), r=radius, fill=fill, stroke=stroke))
    return None

def saveSvg(PDwg: Drawing) -> None:
    filename = input("Insert filename: ")
    print(f'Saving file to "{filename}"')
    choice = input("Proceed (y/n)?: ")
    if choice.lower() == "y":
        PDwg.saveas(filename, pretty=True, indent=2)
        print("Vector saved successfully!")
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
