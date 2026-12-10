from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object para la pantalla del carrito de compras de SauceDemo."""

    ITEMS_CARRITO = (By.CLASS_NAME, "cart_item")
    NOMBRE_ITEM_CARRITO = (By.CLASS_NAME, "inventory_item_name")
    BOTON_CHECKOUT = (By.ID, "checkout")
    BOTON_CONTINUAR_COMPRANDO = (By.ID, "continue-shopping")

    def esta_cargada(self) -> bool:
        self.esperar_visible(self.BOTON_CHECKOUT)
        return "/cart.html" in self.obtener_url_actual()

    def tiene_productos(self) -> bool:
        elementos = self.esperar_visible(self.ITEMS_CARRITO)
        visible = elementos.is_displayed()
        self.logger.info(f"Producto visible en el carrito: {visible}")
        return visible

    def obtener_nombres_productos(self) -> list[str]:
        self.esperar_visible(self.ITEMS_CARRITO)
        items = self.driver.find_elements(*self.NOMBRE_ITEM_CARRITO)
        nombres = [item.text.strip() for item in items]
        self.logger.info(f"Productos en carrito: {nombres}")
        return nombres

    def ir_a_checkout(self) -> None:
        self.hacer_clic(self.BOTON_CHECKOUT, descripcion="botón checkout")