from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
import time

def login_and_get_message():
    # Создание экземпляра драйвера Firefox
    driver = webdriver.Firefox()
    
    try:
        print("1. Открытие браузера Firefox...")
        
        # 1. Перейти на страницу авторизации
        driver.get("http://the-internet.herokuapp.com/login")
        print("   Перешли на страницу: http://the-internet.herokuapp.com/login")
        
        # Дать странице время на загрузку
        time.sleep(2)
        
        # 2. Найти поле username и ввести значение
        username_field = driver.find_element(By.ID, "username")
        username_field.send_keys("tomsmith")
        print("   Ввели username: tomsmith")
        
        # 3. Найти поле password и ввести значение
        password_field = driver.find_element(By.ID, "password")
        password_field.send_keys("SuperSecretPassword!")
        print("   Ввели password: SuperSecretPassword!")
        
        # 4. Найти кнопку Login и нажать на неё
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()
        print("   Нажали кнопку Login")
        
        # Ждем, чтобы страница обновилась после авторизации
        time.sleep(2)
        
        # 5. Найти текст с зеленой плашки (сообщение об успешном входе)
        # Сообщение находится в элементе с id="flash" и классом "success"
        flash_message = driver.find_element(By.ID, "flash")
        
        # 6. Вывести текст в консоль
        message_text = flash_message.text.strip()
        print("\n" + "="*50)
        print("ТЕКСТ С ЗЕЛЕНОЙ ПЛАШКИ:")
        print("="*50)
        print(message_text)
        print("="*50 + "\n")
        
        # 7. Дополнительно: вывести только чистый текст без "×"
        if "×" in message_text:
            clean_message = message_text.split("×")[-1].strip()
            print("Чистый текст сообщения:")
            print(f"'{clean_message}'")
        
        print("✅ Авторизация выполнена успешно!")
        
    except Exception as e:
        print(f"❌ Произошла ошибка: {e}")
        
    finally:
        # 8. Закрыть браузер
        print("Закрытие браузера...")
        driver.quit()
        print("Браузер закрыт.")

# Запуск функции
if __name__ == "__main__":
    login_and_get_message()