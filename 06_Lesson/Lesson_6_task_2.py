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
        
        # Явное ожидание: ждем полной загрузки страницы
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        print("   ✓ Страница полностью загружена")
        
        # Явное ожидание: ждем появления основного контейнера
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        print("   ✓ Основная структура страницы загружена")
        
        # Шаг 4: Находим поле ввода
        print("\n3. Ищем поле ввода...")
        # На этой странице поле ввода имеет ID 'newButtonName'
        input_field = wait.until(
            EC.presence_of_element_located((By.ID, "newButtonName"))
        )
        
        # Явное ожидание: ждем пока поле станет видимым и доступным для ввода
        wait.until(EC.element_to_be_clickable((By.ID, "newButtonName")))
        print("   ✓ Поле ввода найдено и готово для ввода")
        
        # Шаг 5: Вводим текст "SkyPro" в поле ввода
        print("\n4. Вводим текст 'SkyPro'...")
        input_field.clear()  # Очищаем поле, если там что-то есть
        
        # Явное ожидание: проверяем что поле очистилось
        wait.until(lambda d: d.find_element(By.ID, "newButtonName").get_attribute("value") == "")
        
        input_field.send_keys("SkyPro")
        
        # Явное ожидание: проверяем что текст введен
        wait.until(
            lambda d: d.find_element(By.ID, "newButtonName").get_attribute("value") == "SkyPro"
        )
        print("   ✓ Текст 'SkyPro' успешно введен")
        
        # Шаг 6: Находим синюю кнопку
        print("\n5. Ищем синюю кнопку...")
        # Синяя кнопка имеет ID 'updatingButton'
        blue_button = wait.until(
            EC.element_to_be_clickable((By.ID, "updatingButton"))
        )
        
        # Проверяем начальный текст кнопки
        initial_text = blue_button.text.strip()
        print(f"   ✓ Синяя кнопка найдена, начальный текст: '{initial_text}'")
        
        # Шаг 7: Нажимаем на синюю кнопку
        print("\n6. Нажимаем на синюю кнопку...")
        
        # Явное ожидание: убеждаемся что кнопка все еще кликабельна
        wait.until(EC.element_to_be_clickable((By.ID, "updatingButton")))
        blue_button.click()
        print("   ✓ Кнопка нажата")
        
        # Шаг 8: Ждем, пока текст кнопки изменится на "SkyPro"
        print("\n7. Ждем изменения текста кнопки...")
        
        # Используем несколько вариантов явных ожиданий:
        
        # Вариант 1: Ждем конкретного текста "SkyPro"
        wait.until(
            EC.text_to_be_present_in_element((By.ID, "updatingButton"), "SkyPro")
        )
        
        # Вариант 2: Ждем пока текст изменится (не равен начальному)
        wait.until(
            lambda d: d.find_element(By.ID, "updatingButton").text.strip() != initial_text
        )
        
        # Вариант 3: Ждем пока элемент станет видимым с новым текстом
        wait.until(
            EC.visibility_of_element_located((By.ID, "updatingButton"))
        )
        
        print("   ✓ Текст кнопки изменился")
        
        # Шаг 9: Получаем обновленный текст кнопки
        updated_button = wait.until(
            EC.presence_of_element_located((By.ID, "updatingButton"))
        )
        button_text = updated_button.text.strip()
        
        # Явное ожидание: дополнительная проверка через assert
        assert button_text == "SkyPro", f"Ожидался текст 'SkyPro', получен '{button_text}'"
        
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
        
        # Для отладки
        try:
            driver.save_screenshot("error_textinput.png")
            print("   Скриншот ошибки сохранен: error_textinput.png")
        except:
            pass
            
        return None
        
    finally:
        # Шаг 11: Всегда закрываем браузер
        print("\n8. Закрываем браузер...")
        driver.quit()
        print("   ✓ Браузер закрыт")
        print("\n" + "=" * 50)

# Шаг 12: Запускаем скрипт
if __name__ == "__main__":
    text_input_and_button_click()