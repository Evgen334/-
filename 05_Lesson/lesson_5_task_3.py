from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
import time

# Функция для работы с полем ввода
def input_field_operations():
    # Настройка опций Firefox (опционально)
    options = Options()
    
    # Создание экземпляра драйвера Firefox
    driver = webdriver.Firefox(options=options)
    
    try:
        print("1. Открытие браузера Firefox...")
        
        # 1. Перейти на страницу
        driver.get("http://the-internet.herokuapp.com/inputs")
        print("   Перешли на страницу: http://the-internet.herokuapp.com/inputs")
        
        # Дать странице время на загрузку
        time.sleep(2)
        
        # 2. Найти поле ввода
        # На этой странице поле ввода имеет тип "number"
        input_field = driver.find_element(By.CSS_SELECTOR, "input[type='number']")
        print("   Найдено поле ввода")
        
        # 3. Ввести текст "Sky"
        input_field.send_keys("Sky")
        print("   Ввели текст: Sky")
        time.sleep(1)  # Пауза для наглядности
        
        # 4. Очистить поле
        input_field.clear()
        print("   Очистили поле")
        time.sleep(1)  # Пауза для наглядности
        
        # 5. Ввести текст "Pro"
        input_field.send_keys("Pro")
        print("   Ввели текст: Pro")
        time.sleep(1)  # Пауза для наглядности
        
        # Проверка результата (опционально)
        current_value = input_field.get_attribute("value")
        print(f"   Текущее значение поля: {current_value}")
        
        print("✅ Все операции успешно выполнены!")
        
    except Exception as e:
        print(f"❌ Произошла ошибка: {e}")
        
    finally:
        # 6. Закрыть браузер
        print("Закрытие браузера...")
        driver.quit()
        print("Браузер закрыт.")

# Запуск функции
if __name__ == "__main__":
    input_field_operations()