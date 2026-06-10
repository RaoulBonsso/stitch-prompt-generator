"""Build a precise, structured design-brief prompt for Google Stitch."""

from .knowledge_base import MOODS, PLATFORM_TEMPLATES


class UnknownMoodError(ValueError):
    pass


class UnknownPlatformError(ValueError):
    pass


def available_moods() -> list[str]:
    return sorted(MOODS)


def available_platforms() -> list[str]:
    return sorted(PLATFORM_TEMPLATES)


def build_prompt(
    project_name: str,
    mood: str,
    platform: str,
    industry: str = "",
    audience: str = "",
    screens: list[str] | None = None,
    language: str = "fr",
) -> str:
    """Return a Stitch-ready design brief as plain text.

    Args:
        project_name: Name of the product/project.
        mood: Key into MOODS (design direction).
        platform: Key into PLATFORM_TEMPLATES (screen set).
        industry: Free-text industry/niche, included for context.
        audience: Free-text target audience description.
        screens: Optional list of screen names overriding the platform
            defaults. Screens not found in the platform template are
            included with a generic placeholder description.
        language: Language code, only "fr" and "en" are supported.

    Raises:
        UnknownMoodError: if `mood` is not in MOODS.
        UnknownPlatformError: if `platform` is not in PLATFORM_TEMPLATES.
    """
    if mood not in MOODS:
        raise UnknownMoodError(
            f"Mood inconnu: '{mood}'. Options: {', '.join(available_moods())}"
        )
    if platform not in PLATFORM_TEMPLATES:
        raise UnknownPlatformError(
            f"Plateforme inconnue: '{platform}'. Options: {', '.join(available_platforms())}"
        )

    mood_data = MOODS[mood]
    platform_data = PLATFORM_TEMPLATES[platform]

    screen_map = dict(platform_data["screens"])
    if screens:
        ordered_screens = {}
        for name in screens:
            ordered_screens[name] = screen_map.get(
                name,
                "Écran sur-mesure : adapter la mise en page à son objectif "
                "tout en respectant la palette et la typographie ci-dessus.",
            )
    else:
        ordered_screens = screen_map

    palette = mood_data["palette"]
    fonts = mood_data["fonts"]

    lines: list[str] = []
    lines.append(f"# Brief de design pour Stitch — {project_name}")
    lines.append("")
    if industry:
        lines.append(f"**Secteur / contexte :** {industry}")
    if audience:
        lines.append(f"**Public cible :** {audience}")
    lines.append(f"**Plateforme :** {platform_data['label']}")
    lines.append(f"**Direction artistique :** {mood_data['label']} — {mood_data['description']}")
    lines.append("")

    lines.append("## Palette de couleurs (à respecter strictement)")
    lines.append(f"- Primaire : `{palette['primary']}`")
    lines.append(f"- Secondaire : `{palette['secondary']}`")
    lines.append(f"- Accent (CTA, liens, éléments interactifs) : `{palette['accent']}`")
    lines.append(f"- Fond : `{palette['background']}`")
    lines.append(f"- Surface (cartes, sections) : `{palette['surface']}`")
    lines.append("")

    lines.append("## Typographie")
    lines.append(f"- Titres : {fonts['heading']}")
    lines.append(f"- Corps de texte : {fonts['body']}")
    lines.append(f"- Note : {fonts['note']}")
    lines.append("")

    lines.append("## Architecture des écrans")
    for screen_name, screen_desc in ordered_screens.items():
        lines.append(f"### {screen_name}")
        lines.append(screen_desc)
        lines.append("")

    lines.append("## Instructions pour Stitch")
    lines.append(
        "Génère des maquettes haute-fidélité (mobile et desktop) pour chaque écran "
        "ci-dessus, en appliquant strictement la palette de couleurs et la "
        "typographie définies. Garde une cohérence visuelle totale entre les "
        "écrans (mêmes composants, mêmes espacements, même style d'icônes)."
    )
    if language == "en":
        lines.append("Generate all UI copy in English.")
    else:
        lines.append("Génère tous les textes d'interface en français.")

    return "\n".join(lines)
