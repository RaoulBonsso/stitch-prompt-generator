import subprocess
import sys


def run_cli(args):
    return subprocess.run(
        [sys.executable, "-m", "stitch_prompt_gen.cli", *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_cli_prints_prompt_to_stdout():
    result = run_cli(
        [
            "--name",
            "CVForge AI",
            "--mood",
            "minimal-modern",
            "--platform",
            "landing-page",
        ]
    )

    assert result.returncode == 0
    assert "CVForge AI" in result.stdout
    assert "Palette de couleurs" in result.stdout


def test_cli_writes_to_output_file(tmp_path):
    output_file = tmp_path / "brief.md"

    result = run_cli(
        [
            "--name",
            "ZenFlow",
            "--mood",
            "warm-friendly",
            "--platform",
            "mobile-app",
            "--output",
            str(output_file),
        ]
    )

    assert result.returncode == 0
    content = output_file.read_text(encoding="utf-8")
    assert "ZenFlow" in content


def test_cli_rejects_invalid_mood():
    result = run_cli(
        [
            "--name",
            "Test",
            "--mood",
            "not-a-mood",
            "--platform",
            "landing-page",
        ]
    )

    assert result.returncode != 0
    assert "invalid choice" in result.stderr


def test_cli_custom_screens_and_language():
    result = run_cli(
        [
            "--name",
            "Test",
            "--mood",
            "tech-futuristic",
            "--platform",
            "dashboard",
            "--screens",
            "Vue d'ensemble, Écran custom",
            "--language",
            "en",
        ]
    )

    assert result.returncode == 0
    assert "### Vue d'ensemble" in result.stdout
    assert "### Écran custom" in result.stdout
    assert "Generate all UI copy in English." in result.stdout
