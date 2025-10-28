from core.logger import log_event
from core.message_format import create_message
from utils.helpers import simple_normalize

def _generate_response(message_text: str) -> str:
    """
    Transformación inicial y respuestas placeholder.
    Aquí añadiremos más lógica en la Fase 2.
    """
    text = simple_normalize(message_text)

    # Reglas básicas de ejemplo:
    if text in ("hola", "buenos días", "buenas tardes", "buenas noches"):
        return "Muy buenas. Por ahora estoy en fase inicial; en breve podré ejecutar comandos."
    if text.startswith("¿") or text.endswith("?"):
        return "He recibido una pregunta. Actualmente respondo con capacidad limitada."
    return "He recibido su mensaje y lo registro. En próximas fases podré procesarlo mejor."

def process_input(user_input: str) -> str:
    log_event("info", f"Entrada del usuario: {user_input}")
    msg = create_message("input", user_input, "user")

    try:
        response_text = _generate_response(user_input)
        response = create_message("response", response_text, "sofia")
        log_event("info", f"Respuesta: {response_text}")
        return response["content"]
    except Exception as e:
        log_event("error", f"Error en process_input: {e}")
        err = create_message("error", "Se produjo un error interno.", "sofia")
        return err["content"]
