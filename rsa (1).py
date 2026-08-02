#!/usr/bin/env python3
"""
Implémentation pédagogique du chiffrement RSA.

Projet tutoré — Université Paris 8 (L3 Mathématiques, UE Théorie de
l'information) : "Les nombres premiers dans le chiffrement/déchiffrement RSA".

Ce script illustre les étapes mathématiques du RSA :
  1. Génération de deux nombres premiers p et q
  2. Calcul du modulus n = p * q et de l'indicatrice d'Euler phi(n)
  3. Choix de l'exposant public e, premier avec phi(n)
  4. Calcul de l'exposant privé d, inverse modulaire de e
  5. Chiffrement : c = m^e mod n
  6. Déchiffrement : m = c^d mod n

⚠️ Usage pédagogique uniquement : les tailles de clés utilisées ici (quelques
dizaines de bits) sont bien trop petites pour un usage réel. Un RSA en
production utilise des clés de 2048 à 4096 bits.
"""

import math
import random

from sympy import isprime, mod_inverse


def generer_nombre_premier(bits: int = 16) -> int:
    """Génère un nombre premier aléatoire sur un nombre de bits donné."""
    while True:
        candidat = random.getrandbits(bits)
        if candidat > 2 and isprime(candidat):
            return candidat


def generer_cles(bits: int = 16):
    """Génère une paire de clés RSA (clé publique, clé privée)."""
    p = generer_nombre_premier(bits)
    q = generer_nombre_premier(bits)
    while q == p:
        q = generer_nombre_premier(bits)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 3
    while math.gcd(e, phi) != 1:
        e += 2

    d = mod_inverse(e, phi)

    return (n, e), (n, d), (p, q)


def chiffrer(message: int, cle_publique: tuple[int, int]) -> int:
    n, e = cle_publique
    return pow(message, e, n)


def dechiffrer(chiffre: int, cle_privee: tuple[int, int]) -> int:
    n, d = cle_privee
    return pow(chiffre, d, n)


def chiffrer_texte(texte: str, cle_publique: tuple[int, int]) -> list[int]:
    """Chiffre un texte lettre par lettre (A=1, B=2, ..., Z=26)."""
    return [chiffrer(ord(c.upper()) - ord('A') + 1, cle_publique) for c in texte]


def dechiffrer_texte(chiffres: list[int], cle_privee: tuple[int, int]) -> str:
    lettres = [chr(dechiffrer(c, cle_privee) - 1 + ord('A')) for c in chiffres]
    return "".join(lettres)


def demo():
    print("=== Démonstration RSA ===\n")

    cle_publique, cle_privee, (p, q) = generer_cles(bits=16)
    n, e = cle_publique
    _, d = cle_privee

    print(f"Nombres premiers choisis : p = {p}, q = {q}")
    print(f"Modulus n = p * q = {n}")
    print(f"Clé publique : (n={n}, e={e})")
    print(f"Clé privée  : (n={n}, d={d})\n")

    mot = "CHAT"
    print(f"Message à chiffrer : {mot}")

    chiffre = chiffrer_texte(mot, cle_publique)
    print(f"Message chiffré     : {chiffre}")

    dechiffre = dechiffrer_texte(chiffre, cle_privee)
    print(f"Message déchiffré   : {dechiffre}")


if __name__ == "__main__":
    demo()
