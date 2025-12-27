import base64
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pytest_html import extras

IMPLICIT_WAIT_SECONDS = 5
SCREENSHOT_ON_FAIL = True
SCREENSHOT_ON_PASS = True

@pytest.fixture
def driver():
    options = Options()

    d = webdriver.Chrome(options=options)
    d.implicitly_wait(IMPLICIT_WAIT_SECONDS)
    d.maximize_window()
    yield d
    d.quit()


def _auto_description(nodeid: str) -> str:
    """
    Auto description generator based only on test file + test function name.
    Works without modifying tests.
    """

    if "test_waits.py::test_dynamic_element_explicit_wait" in nodeid:
        return (
            "Task 1 — Explicit wait (dynamic element):\n"
            "1) Open Dynamic Loading page\n"
            "2) Click Start\n"
            "3) WebDriverWait until '#finish h4' becomes visible\n"
            "4) Assert text == 'Hello World!'"
        )

    if "test_actions.py::test_actions_hover" in nodeid:
        return (
            "Task 2 — Actions (Hover):\n"
            "1) Open Hovers page\n"
            "2) Hover over first avatar using ActionChains.move_to_element\n"
            "3) Verify caption appears"
        )

    if "test_actions.py::test_actions_context_click" in nodeid:
        return (
            "Task 2 — Actions (Right click / context click):\n"
            "1) Open Context Menu page\n"
            "2) Right click on the hot-spot box\n"
            "3) Wait for alert\n"
            "4) Verify alert text\n"
            "5) Accept alert"
        )

    if "test_select.py::test_select_dropdown_multiple_ways" in nodeid:
        return (
            "Task 3 — Select dropdown:\n"
            "1) Open Dropdown page\n"
            "2) Create Select() from <select>\n"
            "3) Select by visible text\n"
            "4) Select by value\n"
            "5) Select by index\n"
            "6) Assert selected option"
        )

    return (
        "Auto description:\n"
        "This test executed successfully. (No custom mapping found in conftest.py)\n"
        f"Test id: {nodeid}"
    )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Attach embedded screenshot + embedded description to pytest-html report,
    without editing test files.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    if "driver" not in item.fixturenames:
        return

    driver = item.funcargs["driver"]

    should_attach = (report.failed and SCREENSHOT_ON_FAIL) or (report.passed and SCREENSHOT_ON_PASS)
    if not should_attach:
        return

    pytest_html = item.config.pluginmanager.getplugin("html")
    if pytest_html is None:
        return

    png_bytes = driver.get_screenshot_as_png()
    b64 = base64.b64encode(png_bytes).decode("utf-8")

    description_text = _auto_description(item.nodeid)

    description_html = f"""
    <div style="margin-top:10px; padding:10px; border:1px solid #ddd; border-radius:8px;">
      <b>Description / Steps:</b>
      <pre style="white-space: pre-wrap; margin: 8px 0 0 0;">{description_text}</pre>
    </div>
    """

    extra = getattr(report, "extra", [])
    extra.append(extras.html(description_html))      
    extra.append(extras.png(b64, name="screenshot")) 
    report.extra = extra
