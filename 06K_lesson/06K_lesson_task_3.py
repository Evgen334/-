import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def browser():
    """Фикстура для создания браузера"""
    firefox_options = webdriver.FirefoxOptions()
    firefox_options.add_argument("--start-maximized")
    
    driver = webdriver.Firefox(options=firefox_options)
    driver.implicitly_wait(10)
    
    yield driver
    driver.quit()

def test_sauce_demo_shopping(browser):
    """Тест покупки товаров в магазине"""
    
    print("\n" + "="*60)
    print("НАЧАЛО ТЕСТА: Покупка товаров в магазине")
    print("="*60)
    
    # 1. Открываем сайт
    print("\n1. Открываем сайт магазина...")
    browser.get("https://www.saucedemo.com/")
    print("   ✓ Сайт открыт")
    
    wait = WebDriverWait(browser, 10)
    wait.until(EC.presence_of_element_located((By.ID, "login-button")))
    
    # 2. Авторизуемся
    print("\n2. Авторизуемся...")
    browser.find_element(By.ID, "user-name").send_keys("standard_user")
    print("   ✓ Введен логин: standard_user")
    
    browser.find_element(By.ID, "password").send_keys("secret_sauce")
    print("   ✓ Введен пароль: secret_sauce")
    
    browser.find_element(By.ID, "login-button").click()
    print("   ✓ Нажата кнопка Login")
    
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_list")))
    print("   ✓ Авторизация успешна")
    
    # 3. Добавляем товары в корзину
    print("\n3. Добавляем товары в корзину...")
    
    products_to_add = [
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt", 
        "Sauce Labs Onesie"
    ]
    
    for product_name in products_to_add:
        try:
            add_button = browser.find_element(
                By.XPATH,
                f"//div[text()='{product_name}']/ancestor::div[@class='inventory_item']//button"
            )
            add_button.click()
            print(f"   ✓ Добавлен товар: {product_name}")
        except:
            print(f"   ✗ Не удалось добавить {product_name}")
    
    # 4. Переходим в корзину
    print("\n4. Переходим в корзину...")
    browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cart_list")))
    print("   ✓ Перешли в корзину")
    
    # 5. Нажимаем Checkout
    print("\n5. Нажимаем Checkout...")
    browser.find_element(By.ID, "checkout").click()
    wait.until(EC.presence_of_element_located((By.ID, "first-name")))
    print("   ✓ Форма заказа открыта")
    
    # 6. Заполняем форму
    print("\n6. Заполняем форму...")
    browser.find_element(By.ID, "first-name").send_keys("Иван")
    print("   ✓ Введено имя: Иван")
    
    browser.find_element(By.ID, "last-name").send_keys("Петров")
    print("   ✓ Введена фамилия: Петров")
    
    browser.find_element(By.ID, "postal-code").send_keys("123456")
    print("   ✓ Введен почтовый индекс: 123456")
    
    # 7. Нажимаем Continue
    print("\n7. Нажимаем Continue...")
    browser.find_element(By.ID, "continue").click()
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "summary_info")))
    print("   ✓ Страница с итогами загружена")
    
    # 8. Читаем итоговую стоимость
    print("\n8. Читаем итоговую стоимость...")
    total_element = browser.find_element(By.CLASS_NAME, "summary_total_label")
    total_text = total_element.text
    
    # Извлекаем сумму (формат "Total: $58.29")
    total_amount = total_text.split(": ")[1]
    print(f"   ✓ Итоговая стоимость: {total_amount}")
    
    # 9. Проверяем сумму
    print("\n9. Проверяем итоговую сумму...")
    expected_total = "$58.29"
    
    assert total_amount == expected_total, \
        f"Ожидалась сумма {expected_total}, получена {total_amount}"
    
    print(f"   ✓ Итоговая сумма верна: {total_amount}")
    
    # 10. Итоги
    print("\n" + "="*60)
    print("ИТОГИ ТЕСТА:")
    print("="*60)
    print(f"• Добавлено товаров: {len(products_to_add)}")
    print(f"• Ожидаемая сумма: {expected_total}")
    print(f"• Фактическая сумма: {total_amount}")
    print("="*60)
    print("✅ ТЕСТ ПРОЙДЕН УСПЕШНО!")
    print("="*60)

# Для запуска без pytest
if __name__ == "__main__":
    firefox_options = webdriver.FirefoxOptions()
    firefox_options.add_argument("--start-maximized")
    
    driver = webdriver.Firefox(options=firefox_options)
    driver.implicitly_wait(10)
    
    try:
        print("Запуск теста магазина...")
        test_sauce_demo_shopping(driver)
        print("\n🎉 Тест выполнен успешно!")
    except AssertionError as e:
        print(f"\n❌ Тест не пройден: {e}")
    except Exception as e:
        print(f"\n⚠️  Ошибка: {e}")
    finally:
        driver.quit()