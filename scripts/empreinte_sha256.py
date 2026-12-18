#!/usr/bin/env python3
"""Calcule ou vérifie l'empreinte SHA-256 d'un fichier local."""

import argparse
import hashlib
import re
import sys
from pathlib import Path


def empreinte_attendue(valeur):
    if not re.fullmatch(r"[a-fA-F0-9]{64}", valeur):
        raise argparse.ArgumentTypeError("attendu : 64 caractères hexadécimaux")
    return valeur.lower()


def main():
    parser = argparse.ArgumentParser(description="Calculer ou vérifier SHA-256 sans modifier le fichier.")
    parser.add_argument("fichier", type=Path, help="fichier local à lire")
    parser.add_argument("--attendu", type=empreinte_attendue, help="empreinte attendue de source fiable")
    args = parser.parse_args()

    digest = hashlib.sha256()
    try:
        with args.fichier.open("rb") as fichier:
            while bloc := fichier.read(1024 * 1024):
                digest.update(bloc)
    except OSError as erreur:
        print(f"Erreur de lecture : {erreur}", file=sys.stderr)
        return 2
    resultat = digest.hexdigest()
    print(f"SHA-256 : {resultat}")
    if args.attendu is not None:
        if resultat != args.attendu:
            print("Empreinte différente : vérification échouée.", file=sys.stderr)
            return 1
        print("Empreinte identique.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
