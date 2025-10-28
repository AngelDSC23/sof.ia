from typing import Any, Dict

def create_message(msg_type: str, content: Any, source: str = "user") -> Dict[str, Any]:
    """
    Estructura estándar de mensajes:
    - msg_type: 'input', 'response', 'error', 'system'
    - content: contenido del mensaje (texto o estructura)
    - source: 'user' o 'sofia'
    """
    return {
        "type": msg_type,
        "content": content,
        "source": source
    }
