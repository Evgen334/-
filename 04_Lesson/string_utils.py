class StringUtils:
    """
    Класс с полезными утилитами для обработки и анализа строк
    """
    
    def capitilize(self, string: str) -> str:
        """
        Принимает на вход текст, делает первую букву заглавной и возвращает этот же текст
        Пример: `capitilize("skypro") -> "Skypro"`
        """
        if string is None:
            return None
        return string.capitalize()
    
    def trim(self, string: str) -> str:
        """
        Принимает на вход текст и удаляет пробелы в начале, если они есть
        Пример: `trim("   skypro") -> "skypro"`
        """
        if string is None:
            return None
        return string.lstrip()
    
    def to_list(self, string: str, delimiter=",") -> list:
        """
        Принимает на вход текст с разделителем и возвращает список строк. \n
        Параметры: \n 
            string: строка для обработки \n
            delimiter: разделитель. По умолчанию запятая (",") \n
        Пример 1: `to_list("a,b,c,d") -> ["a", "b", "c", "d"]`
        Пример 2: `to_list("1:2:3", ":") -> ["1", "2", "3"]`
        """
        if string is None:
            return []
        if string == "":
            return []
        return string.split(delimiter)
    
    def contains(self, string: str, symbol: str) -> bool:
        """
        Возвращает `True`, если строка содержит искомый символ и `False` - если нет \n 
        Параметры: \n 
            string: строка для обработки \n
            symbol: искомый символ \n
        Пример 1: `contains("SkyPro", "S") -> True`
        Пример 2: `contains("SkyPro", "U") -> False`
        """
        if string is None or symbol is None:
            return False
        return symbol in string
    
    def delete_symbol(self, string: str, symbol: str) -> str:
        """
        Удаляет все подстроки из переданной строки \n 
        Параметры: \n 
            string: строка для обработки \n
            symbol: искомый символ для удаления \n
        Пример 1: `delete_symbol("SkyPro", "k") -> "SyPro"`
        Пример 2: `delete_symbol("SkyPro", "Pro") -> "Sky"`
        """
        if string is None or symbol is None:
            return string
        return string.replace(symbol, "")
    
    def starts_with(self, string: str, symbol: str) -> bool:
        """
        Возвращает `True`, если строка начинается с заданного символа и `False` - если нет \n 
        Параметры: \n 
            string: строка для обработки \n
            symbol: искомый символ \n
        Пример 1: `starts_with("SkyPro", "S") -> True`
        Пример 2: `starts_with("SkyPro", "P") -> False`
        """
        if string is None or symbol is None:
            return False
        return string.startswith(symbol)
    
    def end_with(self, string: str, symbol: str) -> bool:
        """
        Возвращает `True`, если строка заканчивается заданным символом и `False` - если нет \n 
        Параметры: \n 
            string: строка для обработки \n
            symbol: искомый символ \n
        Пример 1: `end_with("SkyPro", "o") -> True`
        Пример 2: `end_with("SkyPro", "y") -> False`
        """
        if string is None or symbol is None:
            return False
        return string.endswith(symbol)
    
    def is_empty(self, string: str) -> bool:
        """
        Возвращает `True`, если строка пустая и `False` - если нет \n
        Пример 1: `is_empty("") -> True`
        Пример 2: `is_empty(" ") -> True`
        Пример 3: `is_empty("SkyPro") -> False`
        """
        if string is None:
            return True
        return len(string.strip()) == 0
    
    def list_to_string(self, lst: list, joiner=", ") -> str:
        """
        Преобразует список элементов в строку с указанным разделителем \n 
        Параметры: \n 
            lst: список элементов \n
            joiner: разделитель. По умолчанию запятая (", ") \n
        Пример 1: `list_to_string([1,2,3,4]) -> "1, 2, 3, 4"`
        Пример 2: `list_to_string(["Sky", "Pro"]) -> "Sky, Pro"`
        Пример 3: `list_to_string(["Sky", "Pro"], "-") -> "Sky-Pro"`
        """
        if lst is None:
            return ""
        return joiner.join(map(str, lst))