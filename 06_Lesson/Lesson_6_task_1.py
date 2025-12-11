from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def click_button_and_get_message():
    # 1. Создаем драйвер Chrome
    driver = webdriver.Chrome()
    
    # 2. Создаем объект для ожиданий
    wait = WebDriverWait(driver, 10)
    
    try:
        print("1. Переходим на страницу...")
        
        # 3. Загружаем страницу
        driver.get("http://uitestingplayground.com/ajax")
        
        print("2. Ищем синюю кнопку...")
        
        # 4. Ждем и нажимаем кнопку
        blue_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        )
        blue_button.click()
        print("   Нажали на синюю кнопку")
        
        print("3. Ждем появление зеленой плашки...")
        
        # 5. Ждем появления AJAX-сообщения
        ajax_message = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "p.bg-success"))
        )
        
        # 6. Получаем текст
        message_text = ajax_message.text.strip()
        
        # 7. Выводим результат
        print("\n" + "="*50)
        print("ТЕКСТ ИЗ ЗЕЛЕНОЙ ПЛАШКИ:")
        print("="*50)
        print(f'"{message_text}"')
        print("="*50)
        
        print("\n✅ Готово!")
        
    except Exception as e:
        print(f"❌ Произошла ошибка: {e}")
        
    finally:
        # 8. Всегда закрываем браузер
        print("\n4. Закрываем браузер...")
        driver.quit()
        print("Браузер закрыт")

# 9. Запускаем программу
if __name__ == "__main__":
    click_button_and_get_message()