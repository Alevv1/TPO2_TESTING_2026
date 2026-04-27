"""Conversor entre enteros y números romanos en el rango 1-3999.

Los números romanos clásicos no tienen representación para 0 ni para
valores mayores o iguales a 4000, por lo que ese es el dominio válido.
"""

MIN_VALUE = 1
MAX_VALUE = 3999

_INT_TO_ROMAN_TABLE = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)

_ROMAN_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def int_to_roman(n):
    """Convierte un entero (1-3999) a su representación en números romanos."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("se esperaba un entero")
    if n < MIN_VALUE or n > MAX_VALUE:
        raise ValueError(f"número fuera de rango ({MIN_VALUE}-{MAX_VALUE})")

    resultado = []
    restante = n
    for valor, simbolo in _INT_TO_ROMAN_TABLE:
        while restante >= valor:
            resultado.append(simbolo)
            restante -= valor
    return "".join(resultado)


def roman_to_int(s):
    """Convierte un número romano (1-3999) a su valor entero.

    Acepta entrada en mayúsculas o minúsculas. Rechaza cadenas vacías,
    caracteres no romanos y formas no canónicas como ``IIII`` o ``VV``.
    """
    if not isinstance(s, str):
        raise ValueError("se esperaba una cadena de texto")
    texto = s.strip().upper()
    if not texto:
        raise ValueError("la cadena no puede estar vacía")
    if any(c not in _ROMAN_VALUES for c in texto):
        raise ValueError("la cadena contiene caracteres no romanos")

    total = 0
    valor_anterior = 0
    for caracter in reversed(texto):
        valor = _ROMAN_VALUES[caracter]
        if valor < valor_anterior:
            total -= valor
        else:
            total += valor
        valor_anterior = valor

    if total < MIN_VALUE or total > MAX_VALUE:
        raise ValueError("número romano fuera de rango")

    # Verificación de forma canónica: re-convertir y comparar.
    if int_to_roman(total) != texto:
        raise ValueError("número romano inválido (forma no canónica)")

    return total
