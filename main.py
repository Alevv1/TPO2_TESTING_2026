"""Punto de entrada de la aplicación.

Uso:
    python main.py 2026          -> MMXXVI
    python main.py MMXXVI        -> 2026
    python main.py               -> modo interactivo

Detecta automáticamente si el argumento es entero o cadena romana y
delega en las funciones del módulo ``app.roman_converter``.
"""

import sys

from app.roman_converter import int_to_roman, roman_to_int


def convertir(entrada: str) -> str:
    """Convierte ``entrada`` (entero o romano) a la otra representación."""
    texto = entrada.strip()
    if texto.lstrip("-").isdigit():
        return int_to_roman(int(texto))
    return str(roman_to_int(texto))


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        entrada = " ".join(argv[1:])
    else:
        entrada = input("Ingresá un entero (1-3999) o un número romano: ")

    try:
        print(convertir(entrada))
    except (ValueError, TypeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
