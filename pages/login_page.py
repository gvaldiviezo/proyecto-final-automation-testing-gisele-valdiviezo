from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object para la pantalla de inicio de sesión de SauceDemo."""

    URL = "https://www.saucedemo.com/"

    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_CONTRASENA = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "h3[data-test='error']")

    def abrir(self) -> "LoginPage":
        self.abrir_url(self.URL)
        return self

    def ingresar_usuario(self, usuario: str) -> None:
        self.escribir(self.CAMPO_USUARIO, usuario, descripcion="campo usuario")

    def ingresar_contrasena(self, contrasena: str) -> None:
        self.escribir(
            self.CAMPO_CONTRASENA,
            contrasena,
            ocultar_texto=True,
            descripcion="campo contraseña",
        )

    def hacer_clic_login(self) -> None:
        self.hacer_clic(self.BOTON_LOGIN, descripcion="botón login")

    def login(self, usuario: str, contrasena: str) -> None:
        """Ejecuta el flujo completo de completar credenciales y enviar el formulario."""
        self.logger.info(f"Intentando iniciar sesión con el usuario: '{usuario}'")
        self.ingresar_usuario(usuario)
        self.ingresar_contrasena(contrasena)
        self.hacer_clic_login()

    def obtener_mensaje_error(self) -> str:
        """Devuelve el texto del mensaje de error mostrado en la pantalla de login."""
        texto_error = self.obtener_texto(self.MENSAJE_ERROR)
        self.logger.info(f"Mensaje de error detectado en login: '{texto_error}'")
        return texto_error