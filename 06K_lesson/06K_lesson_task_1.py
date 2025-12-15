import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

@pytest.fixture
def browser():
    """Фикстура для инициализации и закрытия браузера Edge"""
    # Создаем драйвер Edge в полноэкранном режиме
    options = webdriver.EdgeOptions()
    options.add_argument("--start-maximized")  # Открыть на весь экран
    
    driver = webdriver.Edge(options=options)
    driver.implicitly_wait(10)
    
    yield driver
    driver.quit()

def test_form_submission(browser):
    """Тест заполнения формы и проверки подсветки полей"""
    
    print("\n" + "="*60)
    print("НАЧАЛО ТЕСТА: Заполнение формы и проверка подсветки")
    print("="*60)
    
    # ШАГ 1: Открываем страницу
    print("\n1. Открываем страницу...")
    browser.get("https://bonigarcia.dev/selenium-webdriver-java/data-types.html")
    print("   ✓ Страница открыта")
    
    # ШАГ 2: Заполняем форму
    print("\n2. Заполняем форму данными...")
    
    form_data = {
        "first-name": "Иван",
        "last-name": "Петров",
        "address": "Ленина, 55-3",
        "e-mail": "test@skypro.com",
        "phone": "+7985899998787",
        "city": "Москва",
        "country": "Россия",
        "job-position": "QA",
        "company": "SkyPro"
    }
    
    for field_name, value in form_data.items():
        field = browser.find_element(By.NAME, field_name)
        field.send_keys(value)
        print(f"   ✓ Заполнено поле '{field_name}': {value}")
    
    # ШАГ 3: Нажимаем кнопку Submit (исправленная версия)
    print("\n3. Нажимаем кнопку Submit...")
    
    # Находим кнопку
    submit_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    
    # Вариант A: Используем JavaScript для клика (надежнее)
    browser.execute_script("arguments[0].click();", submit_button)
    print("   ✓ Кнопка нажата (через JavaScript)")
    
    # Альтернативный вариант B: ActionChains
    # actions = ActionChains(browser)
    # actions.move_to_element(submit_button).click().perform()
    
    # Альтернативный вариант C: Прокрутка + обычный клик
    # browser.execute_script("arguments[0].scrollIntoView(true);", submit_button)
    # submit_button.click()
    
    # ШАГ 4: Ждем обновления страницы
    wait = WebDriverWait(browser, 10)
    
    # ШАГ 5: Проверяем поле Zip code (должно быть красным)
    print("\n4. Проверяем поле Zip code...")
    
    # Даем время для применения стилей
    wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".alert-danger, .alert-success"))
    )
    
    zip_code_field = browser.find_element(By.NAME, "zip-code")
    zip_classes = zip_code_field.get_attribute("class")
    print(f"   Классы поля Zip code: {zip_classes}")
    
    # Проверяем красную подсветку
    has_red_class = any(
        cls in zip_classes for cls in ["alert-danger", "is-invalid", "invalid", "danger"]
    )
    
    assert has_red_class, "Поле Zip code должно быть подсвечено красным!"
    print("   ✓ Поле Zip code подсвечено красным")
    
    # ШАГ 6: Проверяем остальные поля (должны быть зелеными)
    print("\n5. Проверяем остальные поля...")
    
    green_fields = ["first-name", "last-name", "address", "e-mail", "phone", 
                   "city", "country", "job-position", "company"]
    
    green_count = 0
    
    for field_name in green_fields:
        field = browser.find_element(By.NAME, field_name)
        field_classes = field.get_attribute("class")
        
        # Проверяем зеленую подсветку
        has_green_class = any(
            cls in field_classes for cls in ["alert-success", "is-valid", "valid", "success"]
        )
        
        assert has_green_class, f"Поле {field_name} должно быть подсвечено зеленым!"
        
        green_count += 1
        print(f"   ✓ Поле '{field_name}' подсвечено зеленым")
    
    # ШАГ 7: Выводим итоговый результат
    print("\n" + "="*60)
    print("ИТОГИ ТЕСТА:")
    print("="*60)
    print(f"• Проверено полей: {len(green_fields) + 1}")
    print(f"• Зеленых полей: {green_count}")
    print(f"• Красных полей: 1 (Zip code)")
    print("="*60)
    print("✅ ТЕСТ ПРОЙДЕН УСПЕШНО!")
    print("="*60)

# Для запуска без pytest
if __name__ == "__main__":
    # Создаем драйвер с настройками
    options = webdriver.EdgeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Edge(options=options)
    driver.implicitly_wait(10)
    
    try:
        test_form_submission(driver)
        print("\n🎉 Все тесты пройдены успешно!")
    except AssertionError as e:
        print(f"\n❌ Тест не пройден: {e}")
    except Exception as e:
        print(f"\n⚠️  Ошибка во время выполнения: {e}")
    finally:
        driver.quit()