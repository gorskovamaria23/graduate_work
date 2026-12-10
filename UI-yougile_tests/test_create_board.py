import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import EMAIL, PASSWORD


@allure.title("Создание доски в проекте")
@allure.story("Доски")
@pytest.mark.ui
def test_yougile_create_board(driver):
    BOARD_NAME = "Test Board"  # при повторных прогонах меняйте название
    wait = WebDriverWait(driver, 20)

    with allure.step("Открыть страницу авторизации"):
        driver.get("https://ru.yougile.com/team/")

    with allure.step("Авторизоваться"):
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

    with allure.step("Дождаться загрузки страницы после логина"):
        wait.until(EC.url_contains("/team/"))

    with allure.step("Открыть проект «Пример проекта» в левом меню"):
        project_item = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//*[text()='Пример проекта']"))
        )
        project_item.click()

    with allure.step("Нажать «+» рядом с вкладками досок"):
        create_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='add-new-board']"))
        )
        create_button.click()

    with allure.step("Выбрать «Доска с задачами» в выпадающем меню"):
        menu_item = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//*[contains(text(), 'Доска с задачами')])[last()]")
            )
        )
        menu_item.click()

    with allure.step("Ввести название доски и подтвердить"):
        title_input = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "[placeholder*='азвание']"))
        )
        title_input.send_keys(BOARD_NAME)
        title_input.send_keys(Keys.ENTER)

    with allure.step("Проверить, что доска с названием появилась"):
        wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{BOARD_NAME}')]")
            )
        )
