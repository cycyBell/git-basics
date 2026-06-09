def ispoint(point):
    match point:
        case (0,0):
            return "Origin"
        case (0, y):
            return f"Y={y}"
        case (x, 0):
            return f"X={x}"
        case (x, y):
            return f"({x}, {y})"
print(ispoint((0, 0)))
print(ispoint((0, 5)))
print(ispoint((3, 0)))
print(ispoint((3, 5)))