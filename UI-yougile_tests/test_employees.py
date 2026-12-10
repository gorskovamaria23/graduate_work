import allure
import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import EMAIL, PASSWORD


@allure.title("Приглашение сотрудника в компанию по email")
@allure.story("Сотрудники")
@pytest.mark.ui
def test_yougile_invite_employee(driver):
    INVITE_EMAIL = "new.member3@example.com"  # новый адрес на каждый прогон
    wait = WebDriverWait(driver, 20)

    with allure.step("Авторизоваться"):
        driver.get("https://ru.yougile.com/team/")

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

    with allure.step("Открыть раздел «Моя компания» и окно приглашения"):
        company_item = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//*[text()='Моя компания']"))
        )
        company_item.click()

        invite_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(), 'Пригласить сотрудников по почте')]")
            )
        )
        invite_button.click()

    with allure.step("Ввести email и отправить приглашение"):
        email_field = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "textarea.resize-none.text-sm-regular.overflow-hidden")
            )
        )
        email_field.send_keys(INVITE_EMAIL)
        email_field.send_keys(Keys.ENTER)

        # Если окно не закрылось само — нажать кнопку внутри модалки
        try:
            WebDriverWait(driver, 5).until(
                EC.invisibility_of_element_located(
                    (By.CSS_SELECTOR, "div[data-testid='company-invite-popup']")
                )
            )
        except TimeoutException:
            send_button = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH,
                     "//div[@data-testid='company-invite-popup']"
                     "//*[@role='button'][contains(., 'Пригласить')]")
                )
            )
            send_button.click()

    with allure.step("Проверить, что появилось сообщение об успешном приглашении"):
        wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(text(), 'успешно приглашён')]")
            )
        )

