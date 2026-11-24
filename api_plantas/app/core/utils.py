def ensure_non_empty_patch(data: dict) -> None:
    if not data:
        raise AppException(400, "Debes enviar al menos un campo para actualizar")
