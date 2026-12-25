def binary():
    num = int(input("Enter a number: "))
    bin = ""

    while num > 0:
        r = num % 2
        bin = str(r) + bin
        num = num // 2

    print("Binary number:", bin)

binary()