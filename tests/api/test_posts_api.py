import pytest
import requests
from utils.logger import obtener_logger

logger = obtener_logger("test_posts_api")

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.mark.api
@pytest.mark.smoke
def test_get_post_existente():
    """Valida GET /posts/1: status 200, estructura JSON y campos esperados."""
    logger.info("Consultando GET /posts/1 en JSONPlaceholder...")
    respuesta = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    assert respuesta.status_code == 200, f"Status inesperado: {respuesta.status_code}"
    datos = respuesta.json()

    assert isinstance(datos, dict)
    assert {"id", "userId", "title", "body"}.issubset(datos.keys())
    assert datos["id"] == 1
    assert isinstance(datos["title"], str) and len(datos["title"]) > 0
    logger.info("Validación de GET /posts/1 exitosa.")


@pytest.mark.api
def test_post_crear_y_consultar_recurso():
    """Valida POST /posts (status 201, respuesta JSON) y encadena lectura/validación."""
    payload = {
        "title": "Prueba automatizada con Requests",
        "body": "Validando creación de recurso en framework QA",
        "userId": 1,
    }
    logger.info("Enviando POST /posts para crear un nuevo recurso...")
    respuesta_post = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)

    assert respuesta_post.status_code == 201, f"Status inesperado en POST: {respuesta_post.status_code}"
    creado = respuesta_post.json()

    assert creado["title"] == payload["title"]
    assert creado["body"] == payload["body"]
    assert creado["userId"] == payload["userId"]
    assert "id" in creado

    # Encadenamiento: verificar endpoint base de recursos con el id devuelto
    recurso_id = creado["id"]
    logger.info(f"Recurso creado con ID {recurso_id}. Verificando colección /posts...")
    respuesta_lista = requests.get(f"{BASE_URL}/posts", timeout=10)
    assert respuesta_lista.status_code == 200
    assert isinstance(respuesta_lista.json(), list)
    assert len(respuesta_lista.json()) > 0


@pytest.mark.api
@pytest.mark.exception
def test_delete_post():
    """Valida DELETE /posts/1 y comportamiento ante recurso inexistente."""
    logger.info("Enviando DELETE /posts/1...")
    respuesta_delete = requests.delete(f"{BASE_URL}/posts/1", timeout=10)
    assert respuesta_delete.status_code in (200, 204), (
        f"Status inesperado en DELETE: {respuesta_delete.status_code}"
    )

    logger.info("Verificando GET sobre recurso inexistente /posts/999999...")
    respuesta_no_encontrado = requests.get(f"{BASE_URL}/posts/999999", timeout=10)
    assert respuesta_no_encontrado.status_code == 404