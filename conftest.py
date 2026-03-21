import pytest
from utils.driver_factory import get_driver
from config.config import Config
from utils.screenshot import capture_screenshot


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            test_name = f"{item.name}_{report.when}"
            capture_screenshot(driver, test_name)


@pytest.fixture(scope="function")
def driver():
    driver = get_driver()
    driver.get(Config.BASE_URL)

    yield driver

    driver.quit()