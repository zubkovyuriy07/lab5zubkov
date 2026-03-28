import unittest

# Импортируем вашу функцию (если она в том же файле, импорт не нужен)
def count_vowels(text: str) -> int:
    vowels = "aeiou"
    return sum(1 for char in text.lower() if char in vowels)

class TestVowelCount(unittest.TestCase):
    """
    Задание 5: Протестируйте через Unit-Test.
    """

    def test_standard_string(self):
        # 1. Стандартная строка со смешанным регистром [cite: 23]
        # Проверяем "HeLLo WOrld", ожидаем 3 гласные (e, o, o)
        self.assertEqual(count_vowels("HeLLo WOrld"), 3)

    def test_no_vowels(self):
        # 2. Строка, в которой вообще нет гласных
        self.assertEqual(count_vowels("hmmm"), 0)

    def test_only_vowels(self):
        # 3. Строка, состоящая только из гласных
        self.assertEqual(count_vowels("AEOuI"), 5)

    def test_empty_string(self):
        # 4. Пустая строка
        self.assertEqual(count_vowels(""), 0)

    def test_complex_string(self):
        # 5. Строка с пробелами, цифрами и знаками препинания
        self.assertEqual(count_vowels("123! @# Python 3.10"), 1)

if __name__ == "__main__":
    unittest.main()
