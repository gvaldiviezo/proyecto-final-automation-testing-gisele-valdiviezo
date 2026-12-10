from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from utils.logger import obtener_logger


class BasePage:
    """Clase base para los Page Objects con acciones comunes y esperas explícitas."""

    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
        self.logger = obtener_logger(self.__class__.__name__)

    def abrir_url(self, url: str) -> None:
        self.logger.info(f"Navegando a la URL: {url}")
        self.driver.get(url)

    def esperar_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def esperar_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def hacer_clic(self, locator, descripcion: str = "") -> None:
        elemento = self.esperar_clickable(locator)
        detalle = f" ({descripcion})" if descripcion else ""
        self.logger.info(f"Haciendo clic en {locator}{detalle}")
        elemento.click()

    def escribir(self, locator, texto: str, ocultar_texto: bool = False, descripcion: str = "") -> None:
        campo = self.esperar_visible(locator)
        campo.clear()
        campo.send_keys(texto)
        valor_log = "********" if ocultar_texto else texto
        detalle = f" ({descripcion})" if descripcion else ""
        self.logger.info(f"Escribiendo '{valor_log}' en {locator}{detalle}")

    def obtener_texto(self, locator) -> str:
        elemento = self.esperar_visible(locator)
        return elemento.text.strip()

    def obtener_url_actual(self) -> str:
        return self.driver.current_url