"""Curated design knowledge base: moods (palette + typography) and
platform layout templates (information architecture per screen).

All hex colors and font pairings are deliberately opinionated, sane
defaults meant to give Stitch a precise, internally-consistent brief.
"""

MOODS = {
    "minimal-modern": {
        "label": "Minimaliste / Moderne",
        "description": (
            "Épuré, beaucoup d'espace blanc, typographie sans-serif "
            "géométrique, un seul accent de couleur fort."
        ),
        "palette": {
            "primary": "#111827",
            "secondary": "#6B7280",
            "accent": "#3B82F6",
            "background": "#FFFFFF",
            "surface": "#F9FAFB",
        },
        "fonts": {
            "heading": "Inter",
            "body": "Inter",
            "note": "Sans-serif géométrique, graisses 400/600/700, line-height généreux.",
        },
    },
    "playful-bold": {
        "label": "Ludique / Audacieux",
        "description": (
            "Couleurs vives et contrastées, formes arrondies, "
            "illustrations ludiques, micro-interactions visibles."
        ),
        "palette": {
            "primary": "#FF6B35",
            "secondary": "#FFD23F",
            "accent": "#06D6A0",
            "background": "#FFFFFF",
            "surface": "#FFF8F0",
        },
        "fonts": {
            "heading": "Poppins",
            "body": "Nunito",
            "note": "Coins arrondis (radius >= 12px), icônes pleines, contrastes francs.",
        },
    },
    "corporate-trustworthy": {
        "label": "Corporate / Rassurant",
        "description": (
            "Bleu profond, structure rigoureuse en grille, typographie "
            "lisible et institutionnelle, peu d'effets décoratifs."
        ),
        "palette": {
            "primary": "#1E3A5F",
            "secondary": "#2E5984",
            "accent": "#4FB286",
            "background": "#FFFFFF",
            "surface": "#F4F6F8",
        },
        "fonts": {
            "heading": "Source Sans Pro",
            "body": "Source Sans Pro",
            "note": "Grille 12 colonnes stricte, hiérarchie typographique claire.",
        },
    },
    "luxury-elegant": {
        "label": "Luxe / Élégant",
        "description": (
            "Noir et or, contrastes forts, serif élégante pour les "
            "titres, beaucoup d'espace négatif."
        ),
        "palette": {
            "primary": "#1A1A1A",
            "secondary": "#C9A959",
            "accent": "#8B7355",
            "background": "#FAFAF8",
            "surface": "#F0EDE5",
        },
        "fonts": {
            "heading": "Playfair Display",
            "body": "Lato",
            "note": "Titres en serif fine, corps en sans-serif léger, marges larges.",
        },
    },
    "eco-natural": {
        "label": "Éco-responsable / Naturel",
        "description": (
            "Tons terreux et verts, textures organiques, typographie "
            "chaleureuse et accessible."
        ),
        "palette": {
            "primary": "#2D5A3D",
            "secondary": "#87A878",
            "accent": "#E8B14B",
            "background": "#F7F5F0",
            "surface": "#EDEDE3",
        },
        "fonts": {
            "heading": "Merriweather",
            "body": "Open Sans",
            "note": "Texture papier/organique en fond, icônes line-art.",
        },
    },
    "tech-futuristic": {
        "label": "Tech / Futuriste",
        "description": (
            "Mode sombre, dégradés néon violet/cyan, typographie "
            "technique, accents lumineux sur fond sombre."
        ),
        "palette": {
            "primary": "#0A0E27",
            "secondary": "#7B2FF7",
            "accent": "#00F5D4",
            "background": "#0A0E27",
            "surface": "#151A35",
        },
        "fonts": {
            "heading": "Space Grotesk",
            "body": "IBM Plex Sans",
            "note": "Mode sombre par défaut, dégradés violet->cyan sur les CTA, glow subtil.",
        },
    },
    "warm-friendly": {
        "label": "Chaleureux / Accessible",
        "description": (
            "Tons chauds et accueillants, formes douces, ambiance "
            "humaine, illustrations rondes."
        ),
        "palette": {
            "primary": "#E07A5F",
            "secondary": "#3D405B",
            "accent": "#81B29A",
            "background": "#F4F1DE",
            "surface": "#FFFFFF",
        },
        "fonts": {
            "heading": "Quicksand",
            "body": "Karla",
            "note": "Formes arrondies partout, photos/illustrations chaleureuses.",
        },
    },
}

PLATFORM_TEMPLATES = {
    "landing-page": {
        "label": "Landing page",
        "screens": {
            "Hero": (
                "Titre principal (proposition de valeur en 1 phrase), sous-titre, "
                "1 CTA primaire + 1 CTA secondaire, visuel/illustration à droite."
            ),
            "Fonctionnalités": (
                "Grille de 3 à 4 cartes (icône + titre + description courte) "
                "présentant les bénéfices clés."
            ),
            "Témoignages": (
                "Carrousel ou grille de 3 témoignages clients (avatar, nom, rôle, citation)."
            ),
            "Tarifs": (
                "2 à 3 colonnes de prix avec plan recommandé mis en avant, "
                "liste de fonctionnalités par plan, CTA par plan."
            ),
            "CTA + Footer": (
                "Bandeau CTA final pleine largeur, footer avec liens "
                "(Produit, Société, Légal) et réseaux sociaux."
            ),
        },
    },
    "mobile-app": {
        "label": "Application mobile",
        "screens": {
            "Onboarding": (
                "2 à 3 écrans de présentation (illustration + titre + texte court), "
                "indicateur de progression, bouton 'Suivant'/'Commencer'."
            ),
            "Connexion / Inscription": (
                "Formulaire email/mot de passe, boutons de connexion sociale, "
                "lien 'mot de passe oublié', bascule connexion/inscription."
            ),
            "Accueil": (
                "Barre de navigation inférieure (3-5 onglets), résumé/statistiques "
                "principales en haut, liste ou grille de contenu principal."
            ),
            "Profil": (
                "Photo/avatar, informations utilisateur, liste d'options "
                "(préférences, abonnement, aide)."
            ),
            "Paramètres": (
                "Liste de sections groupées (Compte, Notifications, Apparence, "
                "Confidentialité), interrupteurs et sélecteurs."
            ),
        },
    },
    "dashboard": {
        "label": "Dashboard / Back-office",
        "screens": {
            "Vue d'ensemble": (
                "Barre latérale de navigation fixe, en-tête avec recherche/profil, "
                "rangée de cartes KPI (4 indicateurs), graphique principal en dessous."
            ),
            "Tableau de données": (
                "Tableau avec tri/filtres/pagination, actions par ligne, "
                "barre de filtres au-dessus, bouton d'export."
            ),
            "Vue détail": (
                "En-tête avec informations clés et actions principales, "
                "onglets pour sous-sections, panneau latéral d'informations complémentaires."
            ),
            "Paramètres": (
                "Formulaire en sections (général, équipe, facturation, API), "
                "boutons de sauvegarde par section."
            ),
        },
    },
    "e-commerce": {
        "label": "E-commerce",
        "screens": {
            "Catalogue": (
                "Grille de produits avec filtres latéraux (catégorie, prix, marque), "
                "tri, pagination ou scroll infini."
            ),
            "Page produit": (
                "Galerie d'images, titre, prix, sélecteurs (taille/couleur), "
                "bouton 'Ajouter au panier', description et avis en dessous."
            ),
            "Panier": (
                "Liste des articles (image, nom, quantité, prix), récapitulatif "
                "de commande, code promo, bouton 'Passer commande'."
            ),
            "Checkout": (
                "Formulaire en étapes (livraison, paiement, confirmation), "
                "récapitulatif de commande visible en permanence."
            ),
        },
    },
}
