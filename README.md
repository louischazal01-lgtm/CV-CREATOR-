# CV Creator — Générateur de CV PDF bicolonne

Génère des CVs PDF propres en deux colonnes (teal + blanc) à partir d'un dictionnaire Python.
Testé sur 3 profils réels : Thomas Moreau, João-Pedro Mendes Pereira, Alexandre Laurent.

## Stack

```
Python 3 · reportlab · DejaVu fonts · pdf2image (preview)
```

## Installation

```bash
pip install reportlab pdf2image pillow --break-system-packages
apt-get install -y poppler-utils          # pour la preview PNG
```

## Utilisation rapide

### Exemple Thomas Moreau (intégré)

```bash
python cv_generator.py --output cv_thomas_moreau.pdf --preview
```

### Exemples supplémentaires

```bash
python examples/joao_pedro.py       # nom long → 2 lignes automatiques
python examples/alexandre_laurent.py
```

### Avec photo

```bash
python cv_generator.py --output mon_cv.pdf --photo portrait.jpg --preview
```

## Créer son propre CV

Construisez un dictionnaire `data` et appelez `build_cv()` :

```python
from cv_generator import build_cv, preview

data = {
    'pdf_title':  'CV Prénom Nom',
    'prenom':     'PRÉNOM',
    'nom':        'NOM',
    'initials':   'PN',       # affiché si pas de photo
    'sous_titre': 'Titre du poste',

    'contact': {
        'phone':    '+33 6 xx xx xx xx',
        'email':    'email@example.com',
        'address':  ['Ligne 1,', 'Ligne 2'],   # liste de 1 ou 2 lignes
        'linkedin': 'in/pseudo',
        'permis':   'B',                       # optionnel
    },

    'langues_style': 'inline',  # 'inline' ou 'block'
    'langues': [
        ('Français',  'Langue maternelle'),
        ('Anglais',   'Courant (C1)'),
    ],

    'competences': [
        ('Catégorie :', 'item1, item2, item3'),
    ],

    'interets': ['Intérêt 1', 'Intérêt 2'],

    'resume': [
        "Premier paragraphe de présentation.",
        "Deuxième paragraphe (optionnel).",
    ],

    'experiences': [
        {
            'titre':      'Intitulé du poste',
            'date':       'Mois AAAA – présent',
            'entreprise': 'Entreprise – Ville (XX)',
            'missions': [
                'Mission 1.',
                'Mission 2.',
            ],
        },
    ],

    'formations': [
        {
            'titre':      'Diplôme',
            'date':       'AAAA – AAAA',
            'sous_titre': 'Établissement',
            'detail':     'Mention ou spécialisation (optionnel)',
        },
    ],

    'certifications': [
        ('Titre de la certification', 'AAAA'),
    ],
}

pdf = build_cv(data, output_path='mon_cv.pdf')
preview(pdf)   # génère preview.png — nécessite pdf2image + poppler
```

## Architecture du fichier

```
cv_generator.py          # moteur principal + données Thomas Moreau
examples/
  joao_pedro.py          # nom long — layout 2 lignes auto
  alexandre_laurent.py   # nom moyen — layout 1 ligne auto
```

## Règles clés

| Règle | Détail |
|-------|--------|
| Fonts | DejaVu Sans uniquement — Helvetica casse les accents |
| Colonne gauche | Canvas pur (`draw_wrapped`) — jamais `Paragraph` (efface le fond teal) |
| Nom intelligent | `draw_name()` choisit 1 ou 2 lignes selon la largeur réelle |
| Photo | Clipping circulaire via `saveState/clipPath/restoreState` |
| Initiales | Cercle teal clair + texte teal foncé si pas de photo |

## Palette de couleurs

| Variable | Hex | Usage |
|----------|-----|-------|
| `TEAL`  | `#2D8B7D` | Fond colonne gauche, barres section droite |
| `WHITE` | `#FFFFFF` | Textes gauche, fond droit |
| `BLACK` | `#1C1C1C` | Titres de postes |
| `DARK`  | `#2E2E2E` | Corps de texte |
| `GRAY`  | `#888888` | Dates, entreprises (italique) |
| `LGRAY` | `#CCCCCC` | Séparateur horizontal |
