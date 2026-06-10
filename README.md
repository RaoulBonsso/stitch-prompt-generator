# Stitch Prompt Generator

> Génère un brief de design **précis et cohérent** (palette de couleurs, typographie,
> architecture des écrans) prêt à coller dans [Google Stitch](https://stitch.withgoogle.com/)
> pour produire des maquettes alignées sur un design system.

## Pourquoi

Stitch produit de meilleurs résultats avec des prompts détaillés et structurés. Plutôt
que de réécrire un brief à chaque projet, cet outil combine :

- une **direction artistique** (mood) avec une palette de couleurs et une paire de
  polices cohérentes et déjà éprouvées,
- une **architecture d'écrans** type selon la plateforme (landing page, app mobile,
  dashboard, e-commerce),
- le contexte du projet (secteur, audience),

... pour générer un brief Markdown unique, prêt à copier-coller dans Stitch.

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

## Utilisation

```bash
stitch-prompt-gen \
  --name "CVForge AI" \
  --mood minimal-modern \
  --platform landing-page \
  --industry "Optimisation de CV par IA pour le marché de l'emploi français" \
  --audience "Étudiants et jeunes actifs en recherche d'alternance"
```

Écrire dans un fichier :

```bash
stitch-prompt-gen --name "ZenFlow" --mood warm-friendly --platform mobile-app \
  --output docs/design/stitch-brief.md
```

Personnaliser les écrans générés :

```bash
stitch-prompt-gen --name "Mon Dashboard" --mood tech-futuristic --platform dashboard \
  --screens "Vue d'ensemble,Tableau de données,Facturation"
```

### Options

| Option | Description |
|---|---|
| `--name` | Nom du projet (requis) |
| `--mood` | Direction artistique (requis) — voir liste ci-dessous |
| `--platform` | Type de plateforme (requis) — détermine les écrans par défaut |
| `--industry` | Secteur / contexte (texte libre, optionnel) |
| `--audience` | Public cible (texte libre, optionnel) |
| `--screens` | Liste d'écrans séparés par des virgules (remplace les écrans par défaut) |
| `--language` | `fr` (défaut) ou `en` — langue des textes générés par Stitch |
| `--output` | Fichier de sortie (défaut : stdout) |

### Moods disponibles

| Mood | Description |
|---|---|
| `minimal-modern` | Épuré, espace blanc, sans-serif géométrique, un seul accent |
| `playful-bold` | Couleurs vives, formes arrondies, ludique |
| `corporate-trustworthy` | Bleu profond, grille rigoureuse, institutionnel |
| `luxury-elegant` | Noir et or, serif élégante, espace négatif |
| `eco-natural` | Tons terreux/verts, texture organique, chaleureux |
| `tech-futuristic` | Mode sombre, néon violet/cyan, technique |
| `warm-friendly` | Tons chauds, formes douces, humain |

### Plateformes disponibles

| Platform | Écrans par défaut |
|---|---|
| `landing-page` | Hero, Fonctionnalités, Témoignages, Tarifs, CTA + Footer |
| `mobile-app` | Onboarding, Connexion/Inscription, Accueil, Profil, Paramètres |
| `dashboard` | Vue d'ensemble, Tableau de données, Vue détail, Paramètres |
| `e-commerce` | Catalogue, Page produit, Panier, Checkout |

## Exemple de sortie

Voir [`examples/cvforge-ai-landing.md`](examples/cvforge-ai-landing.md) pour un brief
complet généré pour le projet CVForge AI.

## Tests

```bash
pytest
ruff check .
```
