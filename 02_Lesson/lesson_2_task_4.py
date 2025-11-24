def fizz_buzz(n):

    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

print("Для n = 15:")
fizz_buzz(15)

print("\nДля n = 20:")
fizz_buzz(20)