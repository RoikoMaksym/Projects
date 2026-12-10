def checker(func):
    def inner(number):
        print("Перевіряємо чи менше 1")
        number -= 1
        if number < 1:
            print(f"!!! {number + 1} менше 1, не пройшли")
            return

        return func(number)
    return inner