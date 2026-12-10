# Proyecto Final de Automation Testing — Gisele Valdiviezo

Suite integral de pruebas automatizadas desarrollada con **Python**, **Pytest**, **Selenium WebDriver** (bajo el patrón **Page Object Model — POM**) y **Requests**, con control de versiones en **Git / GitHub**, registro de logs, capturas automáticas ante fallos y reportes HTML.

## Objetivos y cobertura

- **Pruebas de Interfaz Web (`@pytest.mark.ui`)** sobre [SauceDemo](https://www.saucedemo.com/):
  - Inicio de sesión exitoso parametrizado desde datos externos (`datos/usuarios.json`).
  - Escenarios negativos de autenticación parametrizados (usuario bloqueado, credenciales inválidas, campos vacíos).
  - Navegación y validación del catálogo de productos.
  - Interacción con el carrito de compras y actualización del contador.
  - Flujo *End-to-End* (E2E) completo de compra y confirmación de *checkout*.
- **Pruebas de API (`@pytest.mark.api`)** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/):
  - Peticiones `GET`, `POST` y `DELETE`, validación de códigos de estado HTTP, estructura y contenido JSON, y manejo de recursos inexistentes.

## Arquitectura del proyecto

```text
proyecto-final-automation-testing-gisele-valdiviezo/
├── conftest.py              # Fixture del navegador Chrome y hook de capturas en fallos
├── pytest.ini               # Registro de marcadores (smoke, exception, ui, api)
├── requirements.txt         # Dependencias del proyecto
├── README.md                # Documentación general
├── datos/
│   └── usuarios.json        # Datos parametrizados para login y checkout
├── pages/
│   ├── base_page.py         # Clase base con esperas explícitas y acciones comunes
│   ├── login_page.py        # Page Object de inicio de sesión
│   ├── inventory_page.py    # Page Object del catálogo de productos
│   ├── cart_page.py         # Page Object del carrito de compras
│   └── checkout_page.py     # Page Object del flujo de checkout
├── tests/
│   ├── ui/
│   │   ├── test_login_ui.py
│   │   └── test_flujo_compra_ui.py
│   └── api/
│       └── test_posts_api.py
├── utils/
│   └── logger.py            # Configuración de logging en consola y archivo
└── reports/
    ├── reporte.html         # Reporte HTML generado con pytest-html
    ├── framework.log        # Registro detallado de ejecución
    └── screenshots/         # Capturas de pantalla generadas ante fallos en UI
```

## Requisitos e instalación

1. Tener **Python 3.11+** y **Google Chrome** instalados.
2. Clonar el repositorio:
   ```powershell
   git clone [https://github.com/gvaldiviezo/proyecto-final-automation-testing-gisele-valdiviezo.git](https://github.com/gvaldiviezo/proyecto-final-automation-testing-gisele-valdiviezo.git)
   cd proyecto-final-automation-testing-gisele-valdiviezo
   ```
3. Instalar las dependencias del proyecto:
   ```powershell
   py -m pip install -r requirements.txt
   ```
   *(O instalar directamente: `py -m pip install pytest selenium requests pytest-html`)*.

## Ejecución de pruebas

- **Ejecutar toda la suite (UI + API) y generar el reporte HTML:**
  ```powershell
  py -m pytest -v --html=reports/reporte.html --self-contained-html
  ```
- **Ejecutar solo pruebas de UI:**
  ```powershell
  py -m pytest -v -m ui
  ```
- **Ejecutar solo pruebas de API:**
  ```powershell
  py -m pytest -v -m api
  ```
- **Filtrar por marcadores de criticidad o manejo de errores:**
  ```powershell
  py -m pytest -v -m smoke
  py -m pytest -v -m exception
  ```

## Reportes, logs y capturas ante fallos

- **Reporte HTML (`reports/reporte.html`):** Al abrirlo en el navegador muestra el resumen de casos aprobados, fallidos o con error, el tiempo total de ejecución y los detalles de cada prueba.
- **Logs (`reports/framework.log`):** Registra en consola y archivo el paso a paso de la ejecución (navegación, acciones en los Page Objects, peticiones HTTP, aserciones y errores) con fecha y hora.
- **Capturas en fallos (`reports/screenshots/`):** Cuando una prueba de UI falla, el *hook* en `conftest.py` guarda automáticamente una captura `.png` con el nombre del test y la marca de tiempo, y la adjunta al reporte HTML si está activo `pytest-html`.

## Control de versiones y trazabilidad

El proyecto se gestiona en GitHub (`proyecto-final-automation-testing-gisele-valdiviezo`)