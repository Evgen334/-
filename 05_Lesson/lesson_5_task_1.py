from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Инициализация драйвера Chrome
driver = webdriver.Chrome()

try:
    # 1. Открыть страницу
    driver.get("http://uitestingplayground.com/classattr")
    
    # 2. Подождать, пока страница полностью загрузится
    time.sleep(2)  # Простая пауза для гарантированной загрузки
    
    # 3. Поиск синей кнопки по её CSS-классу
    # На странице Classattr синяя кнопка имеет класс 'btn-primary'
    # В контексте этой страницы синяя кнопка - это первая кнопка с классом 'btn-primary'
    blue_button = driver.find_element(By.CSS_SELECTOR, ".btn-primary")
    
    # 4. Кликнуть по кнопке
    blue_button.click()
    
    # 5. Подождать немного, чтобы увидеть результат клика
    time.sleep(3)
    
    print("✅ Скрипт успешно выполнил клик по синей кнопке.")
    
except Exception as e:
    print(f"❌ Произошла ошибка: {e}")
    
finally:
    # 6. Закрыть браузер
    driver.quit()