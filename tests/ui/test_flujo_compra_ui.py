import json
import os
import pytest
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import obtener_logger

logger = obtener_logger("test_flujo_compra_ui")

RUTA_DATOS = os.path.join("datos", "usuarios.json")


def _cargar_datos() -> dict:
    with open(RUTA_DATOS, encoding="utf-8") as archivo:
        return json.load(archivo)


DATOS = _cargar_datos()
USUARIO_VALIDO = DATOS["login_exitoso"][0]
DATOS_CHECKOUT = DATOS["checkout_datos"]


def _iniciar_sesion_valida(driver) -> InventoryPage:
    login_page = LoginPage(driver).abrir()
    login_page.login(USUARIO_VALIDO["username"], USUARIO_VALIDO["password"])
    inventory_page = InventoryPage(driver)
    assert inventory_page.esta_cargada()
    return inventory_page


@pytest.mark.ui
@pytest.mark.smoke
def test_navegacion_y_catalogo(driver):
    """Verifica el título 'Products', que haya productos listados y lee el primero."""
    logger.info("Ejecutando prueba de navegación y catálogo.")
    inventory_page = _iniciar_sesion_valida(driver)

    assert inventory_page.obtener_titulo() == "Products"
    cantidad = inventory_page.obtener_cantidad_productos()
    assert cantidad > 0, "El catálogo debería mostrar al menos un producto."

    nombre, precio = inventory_page.obtener_primer_producto_info()
    assert nombre != "" and precio.startswith("$")


@pytest.mark.ui
@pytest.mark.smoke
def test_agregar_producto_al_carrito(driver):
    """Verifica agregar un producto, actualizar el badge del carrito y verlo dentro de /cart.html."""
    logger.info("Ejecutando prueba de agregar producto al carrito.")
    inventory_page = _iniciar_sesion_valida(driver)
    nombre_producto, _ = inventory_page.obtener_primer_producto_info()

    inventory_page.agregar_primer_producto_al_carrito()
    assert inventory_page.obtener_contador_carrito() == "1"

    inventory_page.ir_al_carrito()
    cart_page = CartPage(driver)
    assert cart_page.esta_cargada()
    assert cart_page.tiene_productos()
    assert nombre_producto in cart_page.obtener_nombres_productos()


@pytest.mark.ui
@pytest.mark.smoke
def test_flujo_e2e_checkout_completo(driver):
    """Prueba End-to-End completa: login -> agregar producto -> carrito -> checkout -> confirmación."""
    logger.info("Ejecutando prueba E2E completa de checkout.")
    inventory_page = _iniciar_sesion_valida(driver)
    inventory_page.agregar_primer_producto_al_carrito()
    inventory_page.ir_al_carrito()

    cart_page = CartPage(driver)
    assert cart_page.esta_cargada()
    cart_page.ir_a_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.completar_informacion_envio(
        DATOS_CHECKOUT["first_name"],
        DATOS_CHECKOUT["last_name"],
        DATOS_CHECKOUT["postal_code"],
    )
    checkout_page.finalizar_compra()

    confirmacion = checkout_page.obtener_mensaje_confirmacion()
    assert DATOS_CHECKOUT["mensaje_confirmacion"] in confirmacion