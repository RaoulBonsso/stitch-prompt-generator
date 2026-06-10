import pytest

from stitch_prompt_gen.generator import (
    UnknownMoodError,
    UnknownPlatformError,
    available_moods,
    available_platforms,
    build_prompt,
)
from stitch_prompt_gen.knowledge_base import MOODS, PLATFORM_TEMPLATES


def test_available_moods_match_knowledge_base():
    assert available_moods() == sorted(MOODS)


def test_available_platforms_match_knowledge_base():
    assert available_platforms() == sorted(PLATFORM_TEMPLATES)


def test_build_prompt_includes_project_name_and_palette():
    prompt = build_prompt(
        project_name="CVForge AI",
        mood="minimal-modern",
        platform="landing-page",
    )

    assert "CVForge AI" in prompt
    palette = MOODS["minimal-modern"]["palette"]
    assert palette["primary"] in prompt
    assert palette["accent"] in prompt


def test_build_prompt_includes_default_screens_for_platform():
    prompt = build_prompt(
        project_name="Test",
        mood="tech-futuristic",
        platform="landing-page",
    )

    for screen_name in PLATFORM_TEMPLATES["landing-page"]["screens"]:
        assert f"### {screen_name}" in prompt


def test_build_prompt_with_custom_screens_overrides_defaults():
    prompt = build_prompt(
        project_name="Test",
        mood="warm-friendly",
        platform="mobile-app",
        screens=["Écran perso", "Accueil"],
    )

    assert "### Écran perso" in prompt
    assert "### Accueil" in prompt
    # A default screen not requested should not appear
    assert "### Onboarding" not in prompt


def test_build_prompt_includes_optional_context():
    prompt = build_prompt(
        project_name="Test",
        mood="eco-natural",
        platform="dashboard",
        industry="Agriculture biologique",
        audience="Petits producteurs locaux",
    )

    assert "Agriculture biologique" in prompt
    assert "Petits producteurs locaux" in prompt


def test_build_prompt_language_english():
    prompt = build_prompt(
        project_name="Test",
        mood="corporate-trustworthy",
        platform="dashboard",
        language="en",
    )

    assert "Generate all UI copy in English." in prompt


def test_unknown_mood_raises():
    with pytest.raises(UnknownMoodError):
        build_prompt(project_name="Test", mood="does-not-exist", platform="landing-page")


def test_unknown_platform_raises():
    with pytest.raises(UnknownPlatformError):
        build_prompt(project_name="Test", mood="minimal-modern", platform="does-not-exist")
