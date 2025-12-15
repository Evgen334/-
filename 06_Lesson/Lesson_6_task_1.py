from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def click_button_and_get_message():
    # 1. Создаем драйвер Chrome
    driver = webdriver.Chrome()
    
    # 2. Создаем объект для явных ожиданий - 25 секунд
    wait = WebDriverWait(driver, 25)
    
    try:
        print("1. Переходим на страницу...")
        
        # 3. Загружаем страницу с явным ожиданием загрузки
        driver.get("http://uitestingplayground.com/ajax")
        
        # Явное ожидание: ждем загрузки страницы (появление body)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        print("   ✓ Страница полностью загружена")
        
        print("\n2. Ищем синюю кнопку...")
        
        # 4. Явное ожидание: ждем пока кнопка станет кликабельной
        blue_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        )
        
        # Проверяем, что кнопка видима
        assert blue_button.is_displayed(), "Кнопка не видна на экране"
        blue_button.click()
        print("   ✓ Нажали на синюю кнопку (кнопка была видима и кликабельна)")
        
        print("\n3. Ждем появление зеленой плашки...")
        
        # 5. Явное ожидание: ждем появления AJAX-сообщения
        # Используем visibility_of_element_located - ждем пока элемент станет видимым
        ajax_message = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "p.bg-success"))
        )
        print("   ✓ Зеленая плашка появилась и стала видимой")
        
        # 6. Получаем текст
        message_text = ajax_message.text.strip()
        
        # Дополнительная проверка: ждем конкретного текста
        wait.until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, "p.bg-success"),
                "Data loaded with AJAX get request."
            )
        )
        print("   ✓ Текст в плашке соответствует ожидаемому")
        
        # 7. Выводим результат
        print("\n" + "="*50)
        print("ТЕКСТ ИЗ ЗЕЛЕНОЙ ПЛАШКИ:")
        print("="*50)
        print(f'"{message_text}"')
        print("="*50)
        
        # Проверка через assert
        expected_text = "Data loaded with AJAX get request."
        assert message_text == expected_text, \
            f"Ожидался текст: '{expected_text}'\nПолучен текст: '{message_text}'"
        
        print(f"\n✓ Проверка пройдена: текст верный")
        print("✅ Готово!")
        
    except Exception as e:
        print(f"\n❌ Произошла ошибка: {e}")
        
        # Для отладки делаем скриншот
        try:
            driver.save_screenshot("ajax_error.png")
            print("   Скриншот ошибки сохранен как 'ajax_error.png'")
        except:
            pass
            
    finally:
        # 8. Всегда закрываем браузер
        print("\n4. Закрываем браузер...")
        driver.quit()
        print("✓ Браузер закрыт")

# 9. Запускаем программу
if __name__ == "__main__":
    click_button_and_get_message()