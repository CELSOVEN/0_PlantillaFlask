import os


class Config:
    """
    Configuración general de la aplicación.
    """

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "clave-temporal-para-desarrollo"
    )

    DEBUG = os.environ.get("FLASK_DEBUG", "True").lower() == "true"