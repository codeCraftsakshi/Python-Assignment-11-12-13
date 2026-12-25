def count_digits():
    num = int(input("Enter a number: "))
    count = 0

    while num > 0:
        count += 1
        num = num // 10

    print("Count of digits:", count)

count_digits()