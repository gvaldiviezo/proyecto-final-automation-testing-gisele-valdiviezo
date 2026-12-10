import os
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from utils.logger import obtener_logger

logger = obtener_logger("conftest")


def _crear_driver_chrome() -> webdriver.Chrome:
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-save-password-bubble")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    }
    chrome_options.add_experimental_option("prefs", prefs)

    service = Service()
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()
    return driver


@pytest.fixture
def driver():
    logger.info("Inicializando navegador Chrome...")
    web_driver = _crear_driver_chrome()
    yield web_driver
    logger.info("Cerrando navegador Chrome...")
    web_driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver is not None:
            screenshots_dir = os.path.join("reports", "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_limpio = item.name.replace("/", "_").replace("\\", "_")
            ruta_captura = os.path.join(screenshots_dir, f"FALLO_{nombre_limpio}_{timestamp}.png")

            try:
                web_driver.save_screenshot(ruta_captura)
                logger.error(f"Test fallido '{item.name}'. Captura guardada en: {ruta_captura}")
                pytest_html = item.config.pluginmanager.getplugin("html")
                if pytest_html is not None:
                    extra = getattr(report, "extra", [])
                    extra.append(pytest_html.extras.png(ruta_captura, name="Captura de fallo"))
                    report.extra = extra
            except Exception as exc:
                logger.error(f"No se pudo guardar la captura de pantalla: {exc}")