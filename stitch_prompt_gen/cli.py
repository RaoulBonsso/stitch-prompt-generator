"""Command-line interface for stitch-prompt-gen."""

import argparse
import sys

from .generator import (
    available_moods,
    available_platforms,
    build_prompt,
)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="stitch-prompt-gen",
        description=(
            "Génère un brief de design précis (palette, typographie, "
            "architecture des écrans) prêt à coller dans Stitch."
        ),
    )
    parser.add_argument("--name", required=True, help="Nom du projet/produit")
    parser.add_argument(
        "--mood",
        required=True,
        choices=available_moods(),
        help="Direction artistique",
    )
    parser.add_argument(
        "--platform",
        required=True,
        choices=available_platforms(),
        help="Type de plateforme (détermine les écrans par défaut)",
    )
    parser.add_argument("--industry", default="", help="Secteur / contexte (texte libre)")
    parser.add_argument("--audience", default="", help="Public cible (texte libre)")
    parser.add_argument(
        "--screens",
        default="",
        help="Liste d'écrans séparés par des virgules (remplace les écrans par défaut)",
    )
    parser.add_argument(
        "--language",
        default="fr",
        choices=["fr", "en"],
        help="Langue des textes générés par Stitch (défaut: fr)",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Fichier de sortie (par défaut: stdout)",
    )

    args = parser.parse_args(argv)

    screens = [s.strip() for s in args.screens.split(",") if s.strip()] or None

    prompt = build_prompt(
        project_name=args.name,
        mood=args.mood,
        platform=args.platform,
        industry=args.industry,
        audience=args.audience,
        screens=screens,
        language=args.language,
    )

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(prompt + "\n")
    else:
        print(prompt)

    return 0


if __name__ == "__main__":
    sys.exit(main())
