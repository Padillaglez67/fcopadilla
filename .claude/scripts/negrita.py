#!/usr/bin/env python3.13
"""Negrita Unicode para LinkedIn: generarla bien y detectarla rota.

Las vocales acentuadas y la ñ NO tienen versión en sans-serif bold. Una frase
en negrita que las lleve sale con esas letras en redonda, en mitad de la
palabra: se ve roto y los lectores de pantalla deletrean el tramo. Por eso la
norma del CLAUDE.md (§9) es elegir frases sin tildes, o dejarlas sin negrita.

    # generar (avisa si la frase no se puede poner en negrita)
    python3.13 -I .claude/scripts/negrita.py gen "El plazo tiene fecha"

    # revisar un texto ya escrito, antes de programarlo
    python3.13 -I .claude/scripts/negrita.py check borrador.txt
    pbpaste | python3.13 -I .claude/scripts/negrita.py check -

`check` devuelve 1 si encuentra algo roto, para poder encadenarlo.
"""

import sys
import unicodedata as ud

MAY, MIN = 0x1D5D4, 0x1D5EE          # 𝗔 y 𝗮
CIF = 0x1D7EC                        # 𝟬, sans-serif bold digit zero
BOLD_INI, BOLD_FIN = 0x1D5D4, 0x1D607  # bloque sans-serif bold completo


def es_negrita(ch: str) -> bool:
    if not ch:
        return False
    return BOLD_INI <= ord(ch) <= BOLD_FIN or CIF <= ord(ch) <= CIF + 9


def es_plana(ch: str) -> bool:
    """Letra normal: la que rompe un tramo en negrita si se cuela dentro."""
    return ch.isalpha() and ord(ch) < 0x2000


def negrita(texto: str) -> str:
    out = []
    for ch in texto:
        if "A" <= ch <= "Z":
            out.append(chr(MAY + ord(ch) - 65))
        elif "a" <= ch <= "z":
            out.append(chr(MIN + ord(ch) - 97))
        elif "0" <= ch <= "9":
            out.append(chr(CIF + ord(ch) - 48))
        else:
            out.append(ch)
    return "".join(out)


def sin_negrita_posible(texto: str) -> list[str]:
    """Letras de `texto` que no tienen forma en negrita."""
    return [c for c in texto if c.isalpha() and not ("a" <= c.lower() <= "z")]


def rotos(texto: str) -> list[tuple[int, str, str]]:
    """Letras planas pegadas a una negrita, es decir, dentro de la palabra.

    Se mira el carácter contiguo sin saltar espacios: una letra normal detrás
    de un espacio es sólo el final del tramo en negrita, no un fallo.
    """
    fallos = []
    for i, ch in enumerate(texto):
        if not es_plana(ch):
            continue
        izq = texto[i - 1] if i else ""
        der = texto[i + 1] if i + 1 < len(texto) else ""
        if es_negrita(izq) or es_negrita(der):
            ini, fin = max(0, i - 35), min(len(texto), i + 35)
            fallos.append((i, ch, texto[ini:fin].replace("\n", " ")))
    return fallos


def main() -> int:
    if len(sys.argv) < 3 or sys.argv[1] not in ("gen", "check"):
        print(__doc__)
        return 2

    modo, arg = sys.argv[1], sys.argv[2]

    if modo == "gen":
        frase = " ".join(sys.argv[2:])
        malas = sin_negrita_posible(frase)
        if malas:
            print(f"NO: {''.join(dict.fromkeys(malas))} no existe en negrita.")
            print("   Reescribe la frase sin tildes ni ñ, o déjala en redonda.")
            return 1
        print(negrita(frase))
        return 0

    texto = sys.stdin.read() if arg == "-" else open(arg, encoding="utf-8").read()
    fallos = rotos(texto)
    if not fallos:
        n = sum(1 for c in texto if es_negrita(c))
        print(f"Bien: {n} caracteres en negrita, ninguno roto.")
        return 0

    print(f"{len(fallos)} caracteres rotos dentro de la negrita:\n")
    for pos, ch, ctx in fallos:
        print(f"  posición {pos}: {ch!r}  {ud.name(ch)}")
        print(f"     …{ctx}…\n")
    return 1


if __name__ == "__main__":
    sys.exit(main())
