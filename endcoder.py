import base64

# создаем фуннкцию для подставления шаблонов
def process_encoding(name, encode_func, decode_func, allow_lowercase=False):
    # запрос encode или decode
    mode = input(
        f"\n[{name}] Выберите действие (1: encode, 2: decode): "
    ).strip()
    text = input("Введите значение: ").strip()
# 1 фуннкция кодирует значение и подставляет все значения под свой лад
    if mode == "1":
        result = encode_func(text.encode("utf-8")).decode("utf-8")
        print(f"Результат: {result}")

# 2 фуннкция декодирует значения и подставляет опять значения под свой лад но с проверкой на то декодирует ли значение декодер
# если все прошло успешно - код выполнится
    elif mode == "2":
        try:
            data = text.encode("utf-8")
            # Для Base16 и Base32 разрешаем ввод строчных букв (a-f / a-z)
            if allow_lowercase:
                result = decode_func(data, casefold=True).decode("utf-8")
            else:
                result = decode_func(data).decode("utf-8")
            print(f"Результат: {result}")
        except Exception as e:
            print(f"Ошибка декодирования ({type(e).__name__}): {e}")
    else:
        print("Некорректный выбор действия.")


while True:
    # переменные принимают string значения и подставляют под них шаблоны текста в фуннкций
    action = input(
        "\nВыберите кодировку (1: Base16, 2: Base32, 3: Base64, 4: Base85, 0: выход): "
    ).strip()

    if action == "1":
        process_encoding(
            "Base16", base64.b16encode, base64.b16decode, allow_lowercase=True
        )
    elif action == "2":
        process_encoding(
            "Base32", base64.b32encode, base64.b32decode, allow_lowercase=True
        )
    elif action == "3":
        process_encoding("Base64", base64.b64encode, base64.b64decode)
    elif action == "4":
        process_encoding("Base85", base64.b85encode, base64.b85decode)
    elif action == "0":
        break
    else:
        print("Некорректный ввод.")
