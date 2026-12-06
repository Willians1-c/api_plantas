import logging
from pathlib import Path
from typing import Literal

import firebase_admin
from firebase_admin import credentials, messaging

logger = logging.getLogger("api_plantas.notifications")

PushNotificationResult = Literal["sent", "invalid_token", "failed", "disabled"]


def initialize_firebase(credentials_path: str | None) -> None:
    if not credentials_path:
        logger.warning("FCM deshabilitado: configura FCM_CREDENTIALS_PATH para habilitarlo")
        return

    try:
        firebase_admin.get_app()
        return
    except ValueError:
        pass

    path = Path(credentials_path).expanduser()
    if not path.is_absolute():
        path = Path(__file__).resolve().parents[2] / path
    if not path.is_file():
        raise FileNotFoundError(f"No se encontró el archivo de credenciales FCM: {path}")

    firebase_admin.initialize_app(credentials.Certificate(str(path)))
    logger.info("Firebase Admin SDK inicializado")


def send_push_notification(
    device_token: str | None,
    title: str,
    body: str,
    data: dict[str, str] | None = None,
) -> PushNotificationResult:
    if not device_token or not device_token.strip():
        return "disabled"

    try:
        firebase_admin.get_app()
    except ValueError:
        logger.error("No se envió la notificación: Firebase Admin SDK no está inicializado")
        return "disabled"

    message = messaging.Message(
        notification=messaging.Notification(title=title, body=body),
        data=data or {},
        token=device_token,
    )
    try:
        messaging.send(message)
    except (messaging.UnregisteredError, messaging.SenderIdMismatchError):
        logger.warning("FCM rechazó un token inválido o expirado")
        return "invalid_token"
    except (firebase_admin.exceptions.FirebaseError, ValueError):
        logger.exception("No se pudo enviar la notificación FCM")
        return "failed"

    return "sent"
