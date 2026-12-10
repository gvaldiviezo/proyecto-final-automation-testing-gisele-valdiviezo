import json
import os
import pytest
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import obtener_logger

logger = obtener_logger("test_login_ui")

RUTA_DATOS = os.path.join("datos", "usuarios.json")


def _cargar_datos_login() -> dict:
    with open(RUTA_DATOS, encoding="utf-8") as archivo:
        return json.load(archivo)


DATOS_LOGIN = _cargar_datos_login()


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.parametrize(
    "caso",
    DATOS_LOGIN["login_exitoso"],
    ids=[item["descripcion"] for item in DATOS_LOGIN["login_exitoso"]],
)
def test_login_exitoso_parametrizado(driver, caso):
    """Verifica el inicio de sesión exitoso y la redirección al inventario."""
    logger.info(f"Iniciando caso positivo de login: {caso['descripcion']}")
    login_page = LoginPage(driver).abrir()
    login_page.login(caso["username"], caso["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.esta_cargada(), "No se cargó la página de inventario tras el login."
    assert caso["url_esperada"] in inventory_page.obtener_url_actual()


@pytest.mark.ui
@pytest.mark.exception
@pytest.mark.parametrize(
    "caso",
    DATOS_LOGIN["login_invalido"],
    ids=[item["descripcion"] for item in DATOS_LOGIN["login_invalido"]],
)
def test_login_credenciales_invalidas_parametrizado(driver, caso):
    """Verifica que se muestre el mensaje de error adecuado ante intentos de login inválidos."""
    logger.info(f"Iniciando caso negativo de login: {caso['descripcion']}")
    login_page = LoginPage(driver).abrir()
    login_page.login(caso["username"], caso["password"])

    mensaje_error = login_page.obtener_mensaje_error()
    assert caso["error_esperado"] in mensaje_error, (
        f"Se esperaba '{caso['error_esperado']}' en el error, pero se obtuvo '{mensaje_error}'."
    )