from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def click_blue_button():
    # Инициализация драйвера Chrome
    driver = webdriver.Chrome()
    
    try:
        # 1. Открыть страницу
        driver.get("http://uitestingplayground.com/dynamicid")
        
        # 2. Подождать загрузки страницы
        time.sleep(2)
        
        # 3. Поиск синей кнопки по тексту
        # На странице dynamicid синяя кнопка имеет текст "Button with Dynamic ID"
        # Или можно искать по классу 'btn-primary'
        blue_button = driver.find_element(By.XPATH, "//button[contains(@class, 'btn-primary')]")
        
        # Альтернативный вариант поиска по тексту:
        # blue_button = driver.find_element(By.XPATH, "//button[text()='Button with Dynamic ID']")
        
        # 4. Кликнуть по кнопке
        blue_button.click()
        
        # 5. Подождать для визуализации
        time.sleep(2)
        
        print("✅ Скрипт успешно выполнил клик по синей кнопке с динамическим ID.")
        
    except Exception as e:
        print(f"❌ Произошла ошибка: {e}")
        
    finally:
        # 6. Закрыть браузер
        driver.quit()

# Запуск функции
if __name__ == "__main__":
    click_blue_button()