from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import EMAIL, PASSWORD


def test_yougile_invite_employee():
    INVITE_EMAIL = "new.member3@example.com"  # новый адрес на каждый прогон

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

    # 2. Открыть «Моя компания» и окно приглашения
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

    # 3. Ввести email и нажать Enter —
    # он превращает адрес в чип и отправляет форму
    email_field = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "textarea.resize-none.text-sm-regular.overflow-hidden")
        )
    )
    email_field.send_keys(INVITE_EMAIL)
    email_field.send_keys(Keys.ENTER)

    # 4. Если окно не закрылось само — нажать кнопку внутри модалки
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

    # 5. Проверить, что приглашение отправилось:
    # появился тост «Пользователь успешно приглашён»
    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(), 'успешно приглашён')]")
        )
    )
