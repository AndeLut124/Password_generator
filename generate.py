import random

def create_password():
    a = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    b = "1234567890"
    c = "!@#$%^&*"

    full = a
    password = []

    print("===Генератор паролей===")

    kolvo = int(input("Введите кол-во символов: "))
    if kolvo <= 4:
        print("Ошибка: слишком коротко")
        exit()

    chifri = input("Нужны цифры? (yes/no): ")
    if chifri == "yes":
        full += b

    spec = input("Нужны спец-символы? (yes/no): ")
    if spec == "yes":
        full += c

    for i in range(kolvo):
        password.append(random.choice(full))

    password1 = "".join(password)
    print(password1)
    p = len(password1)
    return p