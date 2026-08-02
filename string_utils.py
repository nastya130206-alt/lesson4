class StringUtils:
    """
    Класс с полезными утилитами для обработки и анализа строк
    """

    def capitalize(self, string: str) -> str:
        """
        Принимает на вход текст, делает первую букву заглавной
        и возвращает этот же текст
        Пример: `capitilize("skypro") -> "Skypro"`
        """
        return string.capitalize()

    def trim(self, string: str) -> str:
        """
        Принимает на вход текст и удаляет пробелы в начале, если они есть
        Пример: `trim("   skypro") -> "skypro"`
        """
        whitespace = " "
        while string.startswith(whitespace):
            string = string.removeprefix(whitespace)
        return string

    def contains(self, string: str, symbol: str) -> bool:
        if symbol is None:
            raise AttributeError("symbol must be a string, not None")
        if symbol == "":
            return False
        try:
            string.index(symbol)
            return True
        except ValueError:
            return False
    def delete_symbol(self, string: str, symbol: str) -> str:
        if symbol is None:
            raise AttributeError("symbol must be a string, not None")
        if self.contains(string, symbol):
            return string.replace(symbol, "")
        return string





    #коммит для Pull Reguest