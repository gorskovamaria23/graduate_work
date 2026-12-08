from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import EMAIL, PASSWORD

def test_yougile_login():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    # Открыть страницу авторизации https://ru.yougile.com/
    driver.get("https://ru.yougile.com/team/")
    driver.maximize_window()

    email_input = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[autocomplete='email']"))
    )
    # Ввести email в поле E-mail
    email_input.send_keys(EMAIL)

    # Ввести  пароль в поле пароль
    password_input = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[autocomplete='current-password']")
        )
    )
    password_input.send_keys(PASSWORD)

    # Нажать «Войти»
    login_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".bg-action-default[role='button']")
        )
    )
    login_button.click()

    # Ждем загрузки страницы после логина
    wait.until(EC.url_contains("/team/"))

    # Проверяем, что вход выполнен — открылась страница проектов
    assert "/team" in driver.current_url

    driver.quit()

def test_yougile_login():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    # Открыть страницу авторизации https://ru.yougile.com/
    driver.get("https://ru.yougile.com/team/")
    driver.maximize_window()

    email_input = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[autocomplete='email']"))
    )
    # Ввести email в поле E-mail
    email_input.send_keys("gorskovamaria23@gmail.com")

    # Ввести  пароль в поле пароль
    password_input = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[autocomplete='current-password']")
        )
    )
    password_input.send_keys("i!VDc_4RGL7R_MX")

    # Нажать «Войти»
    login_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".bg-action-default[role='button']")
        )
    )
    login_button.click()

    # Ждем загрузки страницы после логина
    wait.until(EC.url_contains("/team/"))

    # Проверяем, что вход выполнен — открылась страница проектов
    assert "/team" in driver.current_url

    driver.quit()

