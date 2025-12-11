from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def text_input_and_button_click():
    print("=" * 50)
    print("СКРИПТ: Ввод текста и изменение названия кнопки")
    print("=" * 50)
    
    # Шаг 1: Создаем драйвер Chrome
    print("\n1. Открываем браузер Chrome...")
    driver = webdriver.Chrome()
    
    # Шаг 2: Создаем объект для явных ожиданий (макс. 10 секунд)
    wait = WebDriverWait(driver, 10)
    
    try:
        # Шаг 3: Переходим на целевую страницу
        print("2. Переходим на страницу...")
        driver.get("http://uitestingplayground.com/textinput")
        print("   Страница загружена: http://uitestingplayground.com/textinput")
        
        # Шаг 4: Находим поле ввода
        print("3. Ищем поле ввода...")
        # На этой странице поле ввода имеет ID 'newButtonName'
        input_field = wait.until(
            EC.presence_of_element_located((By.ID, "newButtonName"))
        )
        print("   Поле ввода найдено")
        
        # Шаг 5: Вводим текст "SkyPro" в поле ввода
        print("4. Вводим текст 'SkyPro'...")
        input_field.clear()  # Очищаем поле, если там что-то есть
        input_field.send_keys("SkyPro")
        print("   Текст введен")
        
        # Шаг 6: Находим синюю кнопку
        print("5. Ищем синюю кнопку...")
        # Синяя кнопка имеет ID 'updatingButton'
        blue_button = wait.until(
            EC.element_to_be_clickable((By.ID, "updatingButton"))
        )
        print("   Синяя кнопка найдена")
        
        # Шаг 7: Нажимаем на синюю кнопку
        print("6. Нажимаем на синюю кнопку...")
        blue_button.click()
        print("   Кнопка нажата")
        
        # Шаг 8: Ждем, пока текст кнопки изменится на "SkyPro"
        print("7. Ждем изменения текста кнопки...")
        # Используем ожидание, пока текст кнопки не станет "SkyPro"
        wait.until(
            EC.text_to_be_present_in_element((By.ID, "updatingButton"), "SkyPro")
        )
        
        # Шаг 9: Получаем обновленный текст кнопки
        updated_button = driver.find_element(By.ID, "updatingButton")
        button_text = updated_button.text.strip()
        
        # Шаг 10: Выводим результат в консоль
        print("\n" + "=" * 50)
        print("РЕЗУЛЬТАТ:")
        print("=" * 50)
        print(f'Текст кнопки: "{button_text}"')
        print("=" * 50)
        
        # Проверяем, соответствует ли результат ожидаемому
        if button_text == "SkyPro":
            print("\n✅ УСПЕХ: Текст кнопки успешно изменен на 'SkyPro'!")
        else:
            print(f"\n⚠️  ВНИМАНИЕ: Полученный текст '{button_text}' не соответствует ожидаемому 'SkyPro'")
        
        return button_text
        
    except Exception as e:
        print(f"\n❌ ОШИБКА: {e}")
        print("   Проверьте:")
        print("   1. Подключение к интернету")
        print("   2. Наличие ChromeDriver")
        print("   3. Правильность локаторов элементов")
        return None
        
    finally:
        # Шаг 11: Всегда закрываем браузер
        print("\n8. Закрываем браузер...")
        driver.quit()
        print("   Браузер закрыт")
        print("\n" + "=" * 50)

# Шаг 12: Запускаем скрипт
if __name__ == "__main__":
    text_input_and_button_click()