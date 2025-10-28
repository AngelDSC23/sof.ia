from core.engine import process_input
from core.logger import log_event

def main() -> None:
    log_event("info", "Sof.ia iniciada (modo consola).")
    print("Sof.ia: Hola. Escribe 'salir' cuando desees terminar.")
    while True:
        try:
            user_input = input("Tú: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nSof.ia: Hasta la próxima.")
            break

        if not user_input:
            print("Sof.ia: No he recibido texto. Por favor escribe algo.")
            continue

        if user_input.lower() in ("salir", "exit", "quit"):
            print("Sof.ia: Hasta la próxima.")
            break

        response = process_input(user_input)
        print(f"Sof.ia: {response}")

if __name__ == "__main__":
    main()
