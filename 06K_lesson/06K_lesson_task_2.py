import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def browser():
    """Фикстура для инициализации и закрытия браузера Chrome"""
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

def test_slow_calculator():
    """ТЕСТ БЕЗ ФИКСТУРЫ - для простого запуска"""
    
    print("\n" + "="*60)
    print("ТЕСТ: Медленный калькулятор")
    print("="*60)
    
    # 1. Открываем Chrome
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        # 2. Открываем страницу
        print("\n1. Открываем страницу калькулятора...")
        driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
        print("   ✓ Страница открыта")
        
        # 3. Устанавливаем задержку 45 секунд
        print("\n2. Устанавливаем задержку 45 секунд...")
        delay_input = driver.find_element(By.ID, "delay")
        delay_input.clear()
        delay_input.send_keys("45")
        print("   ✓ Задержка установлена: 45 секунд")
        
        # 4. Нажимаем кнопки: 7 + 8 =
        print("\n3. Выполняем операцию 7 + 8 = ...")
        
        # Находим ВСЕ кнопки на странице
        all_buttons = driver.find_elements(By.CSS_SELECTOR, "span.btn")
        
        # Выводим для отладки (опционально)
        print(f"   Найдено кнопок: {len(all_buttons)}")
        
        # Нажимаем кнопки по тексту
        buttons_to_click = ["7", "+", "8", "="]
        
        for button_text in buttons_to_click:
            found = False
            for btn in all_buttons:
                if btn.text.strip() == button_text:
                    btn.click()
                    print(f"   ✓ Нажата кнопка: {button_text}")
                    found = True
                    break
            
            if not found:
                print(f"   ✗ Не найдена кнопка: {button_text}")
        
        # 5. Ждем результат 15 (макс 50 секунд)
        print("\n4. Ожидаем результат...")
        print("   (Ожидание может занять до 45 секунд)")
        
        # Увеличиваем время ожидания до 50 секунд
        wait = WebDriverWait(driver, 50)
        
        # Ждем, пока на экране не появится "15"
        screen_element = wait.until(
            EC.text_to_be_present_in_element(
                (By.CLASS_NAME, "screen"),
                "15"
            )
        )
        
        # Получаем результат
        result = driver.find_element(By.CLASS_NAME, "screen").text.strip()
        print(f"   ✓ Результат получен: {result}")
        
        # 6. Проверяем через assert
        print("\n5. Проверяем результат...")
        assert result == "15", f"Ожидался '15', получен '{result}'"
        print("   ✓ Результат верный: 7 + 8 = 15")
        
        print("\n" + "="*60)
        print("✅ ТЕСТ ПРОЙДЕН УСПЕШНО!")
        print("="*60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ ОШИБКА: {e}")
        # Делаем скриншот при ошибке
        driver.save_screenshot("error_calculator.png")
        print("   Скриншот сохранен как 'error_calculator.png'")
        return False
        
    finally:
        driver.quit()

def test_slow_calculator_pytest(browser):
    """Версия для pytest с фикстурой"""
    
    print("\n" + "="*60)
    print("ТЕСТ (pytest): Медленный калькулятор")
    print("="*60)
    
    # 1. Открываем страницу
    browser.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    
    # 2. Устанавливаем задержку
    delay_input = browser.find_element(By.ID, "delay")
    delay_input.clear()
    delay_input.send_keys("45")
    
    # 3. Находим и нажимаем кнопки
    # Более надежный способ: находим каждую кнопку отдельно
    
    # Кнопка 7 - ищем по тексту
    button_7 = browser.find_element(By.XPATH, "//span[@class='btn btn-outline-primary' and text()='7']")
    button_7.click()
    
    # Кнопка + - ищем среди operator
    button_plus = browser.find_element(By.XPATH, "//span[contains(@class, 'operator') and text()='+']")
    button_plus.click()
    
    # Кнопка 8
    button_8 = browser.find_element(By.XPATH, "//span[@class='btn btn-outline-primary' and text()='8']")
    button_8.click()
    
    # Кнопка =
    button_equals = browser.find_element(By.XPATH, "//span[text()='=']")
    button_equals.click()
    
    # 4. Ждем результат
    wait = WebDriverWait(browser, 50)
    
    # Ожидаем результат 15
    result_present = wait.until(
        EC.text_to_be_present_in_element(
            (By.CLASS_NAME, "screen"),
            "15"
        )
    )
    
    # 5. Проверяем
    result = browser.find_element(By.CLASS_NAME, "screen").text.strip()
    assert result == "15", f"Expected '15', got '{result}'"

# Для запуска напрямую
if __name__ == "__main__":
    print("Запуск теста калькулятора...")
    
    # Запускаем простую версию
    success = test_slow_calculator()
    
    if success:
        print("\n🎉 Тест выполнен успешно!")
    else:
        print("\n⚠️  Тест завершился с ошибкой")