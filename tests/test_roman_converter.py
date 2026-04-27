"""Tests automatizados del conversor de números romanos.

Cubren los tres tipos exigidos por el TP:
- Caso exitoso.
- Caso de error.
- Caso borde.
"""

import pytest

from app.roman_converter import int_to_roman, roman_to_int


# ---------------------------------------------------------------------------
# CASOS EXITOSOS
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "entero, esperado",
    [
        (1, "I"),
        (4, "IV"),
        (9, "IX"),
        (58, "LVIII"),
        (1994, "MCMXCIV"),
        (2026, "MMXXVI"),
    ],
)
def test_int_to_roman_valores_validos(entero, esperado):
    """Convierte enteros válidos a su representación romana esperada."""
    assert int_to_roman(entero) == esperado


@pytest.mark.parametrize(
    "romano, esperado",
    [
        ("I", 1),
        ("IV", 4),
        ("IX", 9),
        ("LVIII", 58),
        ("MCMXCIV", 1994),
        ("MMXXVI", 2026),
        ("mmxxvi", 2026),  # acepta minúsculas
    ],
)
def test_roman_to_int_valores_validos(romano, esperado):
    """Convierte cadenas romanas válidas a su valor entero esperado."""
    assert roman_to_int(romano) == esperado


# ---------------------------------------------------------------------------
# CASOS DE ERROR
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("entrada", [0, -1, -100, 4000, 9999])
def test_int_to_roman_fuera_de_rango_lanza_valueerror(entrada):
    """Enteros fuera de [1, 3999] deben rechazarse."""
    with pytest.raises(ValueError):
        int_to_roman(entrada)


@pytest.mark.parametrize("entrada", [3.14, "5", None, [1]])
def test_int_to_roman_tipo_invalido_lanza_typeerror(entrada):
    """Tipos no enteros deben rechazarse con TypeError."""
    with pytest.raises(TypeError):
        int_to_roman(entrada)


@pytest.mark.parametrize(
    "entrada",
    [
        "",          # cadena vacía
        "ABC",       # caracteres no romanos
        "IIII",      # forma no canónica (debería ser IV)
        "VV",        # forma no canónica (debería ser X)
        "MMMM",      # excede el máximo (4000)
        "IC",        # combinación inválida
    ],
)
def test_roman_to_int_entrada_invalida_lanza_valueerror(entrada):
    """Cadenas inválidas o no canónicas deben rechazarse."""
    with pytest.raises(ValueError):
        roman_to_int(entrada)


# ---------------------------------------------------------------------------
# CASOS BORDE
# ---------------------------------------------------------------------------

def test_limite_inferior():
    """El menor valor válido del dominio es 1 ↔ 'I'."""
    assert int_to_roman(1) == "I"
    assert roman_to_int("I") == 1


def test_limite_superior():
    """El mayor valor válido del dominio es 3999 ↔ 'MMMCMXCIX'."""
    assert int_to_roman(3999) == "MMMCMXCIX"
    assert roman_to_int("MMMCMXCIX") == 3999


@pytest.mark.parametrize("n", [1, 4, 9, 100, 500, 999, 2026, 3999])
def test_roundtrip_int_roman_int(n):
    """roman_to_int(int_to_roman(n)) debe ser idempotente para todo n válido."""
    assert roman_to_int(int_to_roman(n)) == n
