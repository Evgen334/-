from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def wait_for_images_and_get_src():
    print("=" * 50)
    print("СКРИПТ: Ожидание загрузки изображений")
    print("=" * 50)
    
    # Шаг 1: Создаем драйвер Chrome
    print("\n1. Открываем браузер Chrome...")
    driver = webdriver.Chrome()
    
    # Шаг 2: Создаем объект для явных ожиданий (макс. 30 секунд для загрузки изображений)
    wait = WebDriverWait(driver, 30)
    
    try:
        # Шаг 3: Переходим на целевую страницу
        print("2. Переходим на страницу...")
        driver.get("https://bonigarcia.dev/selenium-webdriver-java/loading-images.html")
        print("   Страница загружена")
        
        # Шаг 4: Ждем загрузки всех картинок
        print("3. Ожидаем загрузку всех изображений...")
        # Ищем все элементы с изображениями (img) внутри элемента с id='image-container'
        # Ждем, пока количество загруженных изображений не станет 4
        wait.until(
            lambda driver: len(driver.find_elements(By.CSS_SELECTOR, "#image-container img")) >= 4
        )
        
        # Альтернативный вариант: ждем, пока у всех изображений появится атрибут 'src'
        images = driver.find_elements(By.CSS_SELECTOR, "#image-container img")
        print(f"   Найдено {len(images)} изображений")
        
        # Шаг 5: Получаем 3-ю картинку (индексация с 0)
        print("4. Получаем 3-ю картинку...")
        # На странице 4 картинки, нам нужна 3-я (индекс 2)
        third_image = images[2]
        
        # Шаг 6: Получаем значение атрибута src
        src_value = third_image.get_attribute("src")
        
        # Шаг 7: Выводим результат в консоль
        print("\n" + "=" * 50)
        print("РЕЗУЛЬТАТ:")
        print("=" * 50)
        print(f"Атрибут src 3-й картинки:")
        print(f"{src_value}")
        print("=" * 50)
        
        # Дополнительная информация
        print("\nДополнительная информация:")
        print("-" * 30)
        
        # Выводим информацию о всех картинках
        for i, img in enumerate(images, 1):
            img_src = img.get_attribute("src")
            img_alt = img.get_attribute("alt") or "без alt"
            print(f"{i}. {img_src.split('/')[-1][:30]}... (alt: {img_alt})")
        
        return src_value
        
    except IndexError:
        print("❌ ОШИБКА: Не удалось найти 3-ю картинку")
        print("   Проверьте, что все изображения загрузились")
        return None
        
    except Exception as e:
        print(f"\n❌ ОШИБКА: {e}")
        print("   Возможные причины:")
        print("   1. Медленное интернет-соединение")
        print("   2. Страница недоступна")
        print("   3. Изменилась структура страницы")
        return None
        
    finally:
        # Шаг 8: Всегда закрываем браузер
        print("\n5. Закрываем браузер...")
        driver.quit()
        print("   Браузер закрыт")
        print("\n" + "=" * 50)

# Более надежная версия с проверкой загрузки каждой картинки
def wait_for_images_and_get_src_advanced():
    print("\n" + "=" * 50)
    print("РАСШИРЕННАЯ ВЕРСИЯ:")
    print("=" * 50)
    
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 30)
    
    try:
        driver.get("https://bonigarcia.dev/selenium-webdriver-java/loading-images.html")
        
        # Ждем появления контейнера с изображениями
        image_container = wait.until(
            EC.presence_of_element_located((By.ID, "image-container"))
        )
        print("Контейнер с изображениями найден")
        
        # Ждем загрузки всех 4 изображений
        # Проверяем, что у всех изображений есть непустой атрибут src
        images = wait.until(
            lambda driver: [
                img for img in driver.find_elements(By.CSS_SELECTOR, "#image-container img")
                if img.get_attribute("src") and img.get_attribute("src") != ""
            ]
        )
        
        print(f"Загружено {len(images)} изображений")
        
        # Проверяем, что у нас есть хотя бы 3 изображения
        if len(images) < 3:
            print(f"⚠️  Предупреждение: найдено только {len(images)} изображений")
            return None
        
        # Получаем 3-ю картинку
        third_image = images[2]  # Индекс 2 = третья картинка
        src_value = third_image.get_attribute("src")
        
        print(f"\nSRC 3-й картинки: {src_value}")
        
        # Проверяем, что это действительно URL изображения
        if src_value and ("http" in src_value or "data:image" in src_value):
            print("✅ Атрибут src содержит корректный URL изображения")
        else:
            print("⚠️  Атрибут src может быть пустым или некорректным")
        
        return src_value
        
    finally:
        driver.quit()

# Шаг 9: Запускаем скрипт
if __name__ == "__main__":
    print("Запуск основной версии скрипта...")
    result = wait_for_images_and_get_src()
    
    if result:
        print(f"\n✅ УСПЕХ: Получен атрибут src 3-й картинки")
        print(f"   Длина значения: {len(result)} символов")
        print(f"   Начинается с: {result[:50]}...")
    else:
        print("\n❌ СКРИПТ ЗАВЕРШИЛСЯ С ОШИБКОЙ")