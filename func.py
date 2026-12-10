from decorant import checker

@checker
def test(a):
    print(f"число {a + 1} не є менше 1")

test(5)
test(4)
test(3)
test(2)
test(1)
test(0)

def main():
    print("Впишіть 0 для повернення назад")
    a = int(input())
    if a >= 0 :
        test(a)
        return


if __name__ == "__main__":
    main()