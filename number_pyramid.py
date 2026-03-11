def print_number_pyramid(rows):
    for i in range(1, rows + 1):
        spaces = " " * (rows - i)
        numbers = " ".join(str(n) for n in range(1, i + 1))
        print(spaces + numbers)

def print_full_pyramid(rows):
    for i in range(1, rows + 1):
        spaces = " " * (rows - i)
        numbers = " ".join(str(n) for n in range(1, i + 1))
        mirror = " ".join(str(n) for n in range(i - 1, 0, -1))
        if mirror:
            row = numbers + " " + mirror
        else:
            row = numbers
        print(spaces + row)

if __name__ == "__main__":
    rows = 5

    print("Half Pyramid:")
    print_number_pyramid(rows)

    print("\nFull Pyramid:")
    print_full_pyramid(rows)
