import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        s = input("Enter new coordinates as floats in format 'x,y,z': ")
        points = s.split(",")
        try:
            if len(points) != 3:
                raise SyntaxError("Invalid syntax")
            i = 0
            while (i < 3):
                x = float(points[i])
                i += 1
                y = float(points[i])
                i += 1
                z = float(points[i])
                break
            break
        except ValueError as e:
            print(f"Error on parameter '{points[i]}': {e}")
        except SyntaxError as e:
            print(e)
    return (x, y, z)


def print_first(x1: float, y1: float, z1: float) -> None:
    print(f"Got a first tuple: {(x1, y1, z1)}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")


def stat(x1: float, y1: float, z1: float,
         x2: float, y2: float, z2: float) -> None:
    distance = math.sqrt((x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2)
    if x2 == 0 and y2 == 0 and z2 == 0:
        print(f"Distance to center: {distance}")
    else:
        print(f"Distance between the 2 sets of coordinates: {distance}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    x1, y1, z1 = get_player_pos()
    print_first(x1, y1, z1)
    stat(x1, y1, z1, 0, 0, 0)
    print("\nGet a second set of coordinates")
    x2, y2, z2 = get_player_pos()
    stat(x2, y2, z2, x1, y1, z1)
