i = 0
numbers = []

def numbers_loop(i, numbers, limit):
    while i < limit:
        print(f"At the top i is {i}")
        numbers.append(i)

        i = i + 1
        print("Numbers now: ", numbers)
        print(f"At the bottom i is {i}")

        print("The numbers: ")

        for num in numbers:
            print(num)
    return i, numbers

test = numbers_loop(2, [], 10)
