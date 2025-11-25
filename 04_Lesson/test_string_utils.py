import pytest # type: ignore
from string_utils import StringUtils

# Создаем экземпляр класса для тестирования
utils = StringUtils()

# Тесты для функции capitilize
def test_capitilize_positive():
    """Позитивные тесты для capitilize"""
    assert utils.capitilize("skypro") == "Skypro"
    assert utils.capitilize("hello world") == "Hello world"
    assert utils.capitilize("123abc") == "123abc"

def test_capitilize_negative():
    """Негативные тесты для capitilize"""
    assert utils.capitilize("") == ""
    assert utils.capitilize(" ") == " "
    assert utils.capitilize(None) is None
    assert utils.capitilize("Already Capitalized") == "Already capitalized"

# Тесты для функции trim
def test_trim_positive():
    """Позитивные тесты для trim"""
    assert utils.trim("   skypro") == "skypro"
    assert utils.trim("  hello world  ") == "hello world  "
    assert utils.trim("test") == "test"

def test_trim_negative():
    """Негативные тесты для trim"""
    assert utils.trim("") == ""
    assert utils.trim(" ") == ""
    assert utils.trim(None) is None

# Тесты для функции to_list
def test_to_list_positive():
    """Позитивные тесты для to_list"""
    assert utils.to_list("a,b,c,d") == ["a", "b", "c", "d"]
    assert utils.to_list("1:2:3", ":") == ["1", "2", "3"]
    assert utils.to_list("word") == ["word"]

def test_to_list_negative():
    """Негативные тесты для to_list"""
    assert utils.to_list("") == []
    assert utils.to_list("   ") == ["   "]
    assert utils.to_list(None) == []
    assert utils.to_list("a,,b") == ["a", "", "b"]

# Тесты для функции contains
def test_contains_positive():
    """Позитивные тесты для contains"""
    assert utils.contains("SkyPro", "S") is True
    assert utils.contains("SkyPro", "Pro") is True
    assert utils.contains("Hello World", " ") is True

def test_contains_negative():
    """Негативные тесты для contains"""
    assert utils.contains("SkyPro", "U") is False
    assert utils.contains("", "a") is False
    assert utils.contains("test", "") is True
    assert utils.contains(None, "a") is False
    assert utils.contains("test", None) is False

# Тесты для функции delete_symbol
def test_delete_symbol_positive():
    """Позитивные тесты для delete_symbol"""
    assert utils.delete_symbol("SkyPro", "k") == "SyPro"
    assert utils.delete_symbol("SkyPro", "Pro") == "Sky"
    assert utils.delete_symbol("Hello World", " ") == "HelloWorld"

def test_delete_symbol_negative():
    """Негативные тесты для delete_symbol"""
    assert utils.delete_symbol("SkyPro", "X") == "SkyPro"
    assert utils.delete_symbol("", "a") == ""
    assert utils.delete_symbol(None, "a") is None
    assert utils.delete_symbol("test", "") == "test"

# Тесты для функции starts_with
def test_starts_with_positive():
    """Позитивные тесты для starts_with"""
    assert utils.starts_with("SkyPro", "S") is True
    assert utils.starts_with(" Hello", " ") is True
    assert utils.starts_with("123abc", "123") is True

def test_starts_with_negative():
    """Негативные тесты для starts_with"""
    assert utils.starts_with("SkyPro", "P") is False
    assert utils.starts_with("", "a") is False
    assert utils.starts_with(None, "a") is False
    assert utils.starts_with("test", "") is True

# Тесты для функции end_with
def test_end_with_positive():
    """Позитивные тесты для end_with"""
    assert utils.end_with("SkyPro", "o") is True
    assert utils.end_with("SkyPro", "Pro") is True
    assert utils.end_with("Hello ", " ") is True

def test_end_with_negative():
    """Негативные тесты для end_with"""
    assert utils.end_with("SkyPro", "y") is False
    assert utils.end_with("", "a") is False
    assert utils.end_with(None, "a") is False
    assert utils.end_with("test", "") is True

# Тесты для функции is_empty
def test_is_empty_positive():
    """Позитивные тесты для is_empty"""
    assert utils.is_empty("") is True
    assert utils.is_empty(" ") is True
    assert utils.is_empty("  ") is True

def test_is_empty_negative():
    """Негативные тесты для is_empty"""
    assert utils.is_empty("SkyPro") is False
    assert utils.is_empty("  hello  ") is False
    assert utils.is_empty(None) is True
    assert utils.is_empty("123") is False

# Тесты для функции list_to_string
def test_list_to_string_positive():
    """Позитивные тесты для list_to_string"""
    assert utils.list_to_string([1, 2, 3, 4]) == "1, 2, 3, 4"
    assert utils.list_to_string(["Sky", "Pro"]) == "Sky, Pro"
    assert utils.list_to_string(["Sky", "Pro"], "-") == "Sky-Pro"

def test_list_to_string_negative():
    """Негативные тесты для list_to_string"""
    assert utils.list_to_string([]) == ""
    assert utils.list_to_string([""]) == ""
    assert utils.list_to_string(None) == ""
    assert utils.list_to_string(["a", "", "b"]) == "a, , b"