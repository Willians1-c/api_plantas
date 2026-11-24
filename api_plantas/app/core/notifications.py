import logging

logger = logging.getLogger("api_plantas.notifications")


def send_push_notification(device_token: str | None, title: str, body: str, data: dict | None = None) -> None:
    """
    Punto de integracion para Firebase Cloud Messaging (FCM).
    Cuando configures Firebase Admin SDK, reemplaza este log por messaging.send(...).
    """
    if not device_token:
        return
    logger.info(
        "[PUSH SIMULADO] token=%s... | title=%s | body=%s | data=%s",
        device_token[:12],
        title,
        body,
        data or {},
    )
