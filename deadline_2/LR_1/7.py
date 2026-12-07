sym = input("Символ: ")
h = int(input("Высота: "))
w = int(input("Ширина: "))

row = 0
while row < h:
    col = 0
    while col < w:
        if row == 0 or row == h - 1 or col == 0 or col == w - 1:
            print(sym, end="")
        else:
            print(" ", end="")
        col += 1
    print()
    row += 1
