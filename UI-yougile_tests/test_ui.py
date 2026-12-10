import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import EMAIL, PASSWORD


@allure.title("Авторизация в YouGile по email и паролю")
@allure.story("Авторизация")
@pytest.mark.ui
def test_yougile_login(driver):
    wait = WebDriverWait(driver, 10)

    with allure.step("Открыть страницу авторизации"):
        driver.get("https://ru.yougile.com/team/")

    with allure.step("Ввести email"):
        email_input = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "[autocomplete='email']"))
        )
        email_input.send_keys(EMAIL)

    with allure.step("Ввести пароль"):
        password_input = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[autocomplete='current-password']")
            )
        )
        password_input.send_keys(PASSWORD)

    with allure.step("Нажать «Войти»"):
        login_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".bg-action-default[role='button']")
            )
        )
        login_button.click()

    with allure.step("Дождаться загрузки страницы после логина"):
        wait.until(EC.url_contains("/team/"))

    with allure.step("Проверить, что вход выполнен — открылась страница проектов"):
        assert "/team" in driver.current_url, (
            "После входа не открылась страница /team"
        )
