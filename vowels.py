def count_vowels(text: str) -> int:
    """
    Функция подсчитывает количество гласных букв (a, e, i, o, u) в заданной строке.
    Функция должна быть нечувствительна к регистру.
    """
    vowels = "aeiou"
    # Приводим к нижнему регистру и считаем вхождения 
    return sum(1 for char in text.lower() if char in vowels)

# Блок для пользовательского ввода
if __name__ == "__main__":
    user_input = input("Введите строку на английском языке: ")
    result = count_vowels(user_input)
    print(f"Количество гласных букв: {result}")
