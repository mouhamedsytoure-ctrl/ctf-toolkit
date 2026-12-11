#!/usr/bin/env python3
"""
CTF Toolkit - petit decodeur multi-formats.
Teste Base64, Hexadecimal, ROT13 et Cesar sur une chaine.

Usage : python3 ctf_toolkit.py "chaine a decoder"
"""

import sys
import base64
import codecs


def base64_decode(s):
    return base64.b64decode(s + "===").decode("utf-8", "replace")


def hex_decode(s):
    return bytes.fromhex(s.replace(" ", "")).decode("utf-8", "replace")


def rot13(s):
    return codecs.decode(s, "rot_13")


def cesar(s, decalage):
    resultat = ""
    for c in s:
        if c.isalpha():
            base = 65 if c.isupper() else 97
            resultat += chr((ord(c) - base + decalage) % 26 + base)
        else:
            resultat += c
    return resultat


def decoder(s):
    print(f"\nEntree : {s}\n" + "-" * 40)

    try:
        print("Base64      :", base64_decode(s))
    except Exception:
        print("Base64      : (invalide)")

    try:
        print("Hexadecimal :", hex_decode(s))
    except Exception:
        print("Hexadecimal : (invalide)")

    print("ROT13       :", rot13(s))

    print("\nCesar (tous les decalages) :")
    for d in range(1, 26):
        print(f"  +{d:<2} {cesar(s, d)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : python3 ctf_toolkit.py \"chaine a decoder\"")
    else:
        decoder(" ".join(sys.argv[1:]))
