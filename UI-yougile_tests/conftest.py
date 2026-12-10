import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Сохраняет результат теста, чтобы фикстура знала: упал тест или нет."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture
def driver(request):
    """Открывает Chrome перед тестом и гарантированно закрывает после."""
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    yield driver

    # Если тест упал — прикладываем скриншот в Allure
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        allure.attach(
            driver.get_screenshot_as_png(),
            name="screenshot_on_failure",
            attachment_type=allure.attachment_type.PNG,
        )

    driver.quit()
