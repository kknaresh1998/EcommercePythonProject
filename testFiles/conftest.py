import pytest
from pygments.lexer import default
from selenium import webdriver
from datetime import datetime
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import  EdgeChromiumDriverManager
import os
from pytest_html import extras

driver = None

def pytest_addoption(parser):
    #this is for registering option creation into the command line to specify the browser
    parser.addoption(
        "--browser_name", action = "store", default = "firefox", help="browser selection"
    )

@pytest.fixture
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("browser_name")
    # this is for capturing browser name received from command and store into the one variable to send it into if else condition for lsuching that specified browser.
    if browser_name == "firefox":
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        driver.implicitly_wait(5)
    elif browser_name == "edge":
        driver = webdriver.edge(service=EdgeService(EdgeChromiumDriverManager().install()))
        driver.implicitly_wait(5)

    driver.get("https://automationexercise.com/")
    driver.maximize_window()
    yield driver
    driver.close()

# # Hook to capture screenshot on failure
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item):
#     pytest_html = item.config.pluginmanager.getplugin('html')
#     outcome = yield
#     report = outcome.get_result()
#     extra = getattr(report, 'extra', [])
#
#     if report.when == 'call' or report.when == "setup":
#         xfail = hasattr(report, 'wasxfail')
#         if (report.skipped and xfail) or (report.failed and not xfail):
#             reports_dir = os.path.join(os.path.dirname(__file__), 'reports')
#             if not os.path.exists(reports_dir):
#                 os.makedirs(reports_dir)
#             file_name = os.path.join(reports_dir, report.nodeid.replace("::", "_") + ".png")
#             _capture_screenshot(file_name)
#             if file_name:
#                 html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
#                        'onclick="window.open(this.src)" align="right"/></div>' % file_name
#                 extra.append(pytest_html.extras.html(html))
#         report.extra = extra


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("browserInstance", None)

        if driver:
            reports_dir = "Reports/screenshots"
            if not os.path.exists(reports_dir):
                os.makedirs(reports_dir)

            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            file_name = f"{reports_dir}/{item.name}_{timestamp}.png"

            driver.save_screenshot(file_name)

            # Attach screenshot to HTML report
            html = (
                f'<div><img src="{file_name}" '
                f'style="width:300px;height:200px;" '
                f'onclick="window.open(this.src)" '
                f'align="right"/></div>'
            )
            extra.append(extras.image(file_name))

        report.extras = extra

def _capture_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)





