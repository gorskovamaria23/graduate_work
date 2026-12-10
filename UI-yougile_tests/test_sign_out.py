import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import EMAIL, PASSWORD


@allure.title("Выход из аккаунта")
@allure.story("Авторизация")
@pytest.mark.ui
def test_yougile_login(driver):
    wait = WebDriverWait(driver, 10)

    with allure.step("Открыть страницу авторизации"):
        driver.get("https://ru.yougile.com/team/")

    with allure.step("Ввести email и пароль, нажать «Войти»"):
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

    with allure.step("Проверить, что пользователь вошёл в аккаунт"):
        assert "/team" in driver.current_url, "После входа не открылась страница /team"

    with allure.step("Открыть меню профиля, нажав кнопку «Мой профиль»"):
        profile_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(@class,'truncate') and contains(@class,'ml-6')]")
            )
        )
        profile_button.click()

    with allure.step("Нажать «Выход из аккаунта»"):
        quit_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "[data-testid='logout-link']")
            )
        )
        quit_button.click()

    with allure.step("Проверить, что снова открылась форма логина"):
        email_field = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "[autocomplete='email']"))
        )
        assert email_field.is_displayed(), "Не удалось выйти: форма логина не появилась"

