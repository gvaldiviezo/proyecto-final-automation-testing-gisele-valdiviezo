import logging
import os


def obtener_logger(nombre: str = "framework_qa") -> logging.Logger:
    """Configura y devuelve un logger que escribe en consola y en reports/framework.log."""
    logger = logging.getLogger(nombre)
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    os.makedirs("reports", exist_ok=True)
    log_path = os.path.join("reports", "framework.log")

    formato = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formato)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formato)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger