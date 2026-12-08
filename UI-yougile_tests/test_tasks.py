import uuid

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config import EMAIL, PASSWORD

def test_yougile_create_task():
    # Уникальное имя: «Задача для теста-a1b2c3d4»
    TASK_NAME = f"Задача для теста-{uuid.uuid4().hex[:8]}"

    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 20)

    # 1. Авторизация
    driver.get("https://ru.yougile.com/team/")
    driver.maximize_window()
    email_input = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[autocomplete='email']"))
    )
    email_input.send_keys(EMAIL)
    password_input = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[autocomplete='current-password']")
        )
    )
    password_input.send_keys(PASSWORD)
    login_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".bg-action-default[role='button']")
        )
    )
    login_button.click()
    wait.until(EC.url_contains("/team/"))

    # 2. Открыть проект с доской
    project_card = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[text()='новый проект для диплома']")
        )
    )
    project_card.click()

    # 3. Создать задачу в первой колонке
    add_task_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[contains(text(), 'Добавить задачу')]")
        )
    )
    add_task_button.click()

    task_input = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "textarea"))
    )
    task_input.send_keys(TASK_NAME)
    task_input.send_keys(Keys.ENTER)

    # 4. Проверить, что задача появилась на доске
    task_card = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, f"//*[contains(text(), '{TASK_NAME}')]"
                       f"/ancestor::div[@data-testid='board-task-card']")
        )
    )

    # 5. Очистка: открыть меню задачи, удалить, подтвердить
    try:
        # Три точки внутри найденной карточки задачи
        task_menu = task_card.find_element(
            By.CSS_SELECTOR, "div[data-testid='board-task-menu']"
        )
        task_menu.click()

        # Пункт «Удалить» в открывшемся меню
        delete_item = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "div[data-testid='menu-item-delete']")
            )
        )
        delete_item.click()

        # Подтверждение в модалке: красная кнопка «Удалить»
        confirm_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH,
                 "//div[@role='button'][contains(@class, 'bg-action-attention')]")
            )
        )
        confirm_button.click()

        # Проверить, что задача исчезла с доски
        wait.until(
            EC.invisibility_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{TASK_NAME}')]")
            )
        )
        print("Очистка выполнена: задача удалена")
    
    except TimeoutException:
        print(
            "Задача создана, но удалить её автоматически не удалось — "
            "удалите её вручную с доски"
        )
    
