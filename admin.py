def main():
    a = 50
    b = 50
    c = a + b 
    print(c)

main()    


operation = input("Выберите команду (+, -, *, /): ")
a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))
if operation == "+":
    print("Результат:", a + b)
elif operation == "-":
    print("Результат:", a - b)
elif operation == "*":
    print("Результат:", a * b)
elif operation == "/":
    if b != 0:
        print("Результат:", a / b)
    else:
        print("Ошибка: деление на ноль!")
else:
    print("Неизвестная команда!")