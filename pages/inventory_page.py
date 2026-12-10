from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object para la pantalla de inventario / catálogo de SauceDemo."""

    TITULO_SECCION = (By.CSS_SELECTOR, "div.header_secondary_container .title")
    ITEMS_INVENTARIO = (By.CLASS_NAME, "inventory_item")
    NOMBRE_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")
    PRECIO_PRODUCTO = (By.CLASS_NAME, "inventory_item_price")
    BOTONES_AGREGAR = (By.XPATH, "//button[contains(@data-test, 'add-to-cart')]")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    ENLACE_CARRITO = (By.CLASS_NAME, "shopping_cart_link")

    def esta_cargada(self) -> bool:
        """Verifica que el catálogo esté visible y la URL corresponda a /inventory.html."""
        self.esperar_visible(self.TITULO_SECCION)
        return "/inventory.html" in self.obtener_url_actual()

    def obtener_titulo(self) -> str:
        return self.obtener_texto(self.TITULO_SECCION)

    def obtener_cantidad_productos(self) -> int:
        self.esperar_visible(self.ITEMS_INVENTARIO)
        productos = self.driver.find_elements(*self.ITEMS_INVENTARIO)
        return len(productos)

    def obtener_primer_producto_info(self) -> tuple[str, str]:
        """Devuelve una tupla con (nombre, precio) del primer producto visible."""
        self.esperar_visible(self.ITEMS_INVENTARIO)
        primer_producto = self.driver.find_elements(*self.ITEMS_INVENTARIO)[0]
        nombre = primer_producto.find_element(*self.NOMBRE_PRODUCTO).text.strip()
        precio = primer_producto.find_element(*self.PRECIO_PRODUCTO).text.strip()
        self.logger.info(f"Primer producto -> Nombre: {nombre} | Precio: {precio}")
        return nombre, precio

    def agregar_primer_producto_al_carrito(self) -> None:
        self.hacer_clic(self.BOTONES_AGREGAR, descripcion="agregar primer producto al carrito")

    def obtener_contador_carrito(self) -> str:
        return self.obtener_texto(self.CONTADOR_CARRITO)

    def ir_al_carrito(self) -> None:
        self.hacer_clic(self.ENLACE_CARRITO, descripcion="ir al carrito")