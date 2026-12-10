from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object para el flujo de checkout de SauceDemo."""

    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    BOTON_FINALIZAR = (By.ID, "finish")
    MENSAJE_CONFIRMACION = (By.CLASS_NAME, "complete-header")
    MENSAJE_ERROR_CHECKOUT = (By.CSS_SELECTOR, "h3[data-test='error']")

    def completar_informacion_envio(self, nombre: str, apellido: str, codigo_postal: str) -> None:
        self.logger.info("Completando datos de envío en checkout...")
        self.escribir(self.CAMPO_NOMBRE, nombre, descripcion="nombre")
        self.escribir(self.CAMPO_APELLIDO, apellido, descripcion="apellido")
        self.escribir(self.CAMPO_CODIGO_POSTAL, codigo_postal, descripcion="código postal")
        self.hacer_clic(self.BOTON_CONTINUAR, descripcion="continuar checkout")

    def finalizar_compra(self) -> None:
        self.esperar_visible(self.BOTON_FINALIZAR)
        self.hacer_clic(self.BOTON_FINALIZAR, descripcion="finalizar compra")

    def obtener_mensaje_confirmacion(self) -> str:
        mensaje = self.obtener_texto(self.MENSAJE_CONFIRMACION)
        self.logger.info(f"Mensaje de confirmación de compra: '{mensaje}'")
        return mensaje

    def obtener_mensaje_error(self) -> str:
        return self.obtener_texto(self.MENSAJE_ERROR_CHECKOUT)