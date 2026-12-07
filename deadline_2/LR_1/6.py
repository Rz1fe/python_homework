sym = input("Символ: ")
h = int(input("Высота: "))
w = int(input("Ширина: "))

row = 0
while row < h:
    col = 0
    while col < w:
        print(sym, end="")
        col += 1
    print()
    row += 1
