# -*- coding: utf-8 -*-
"""
CV PDF Generator — Two-column teal/white layout
Stack: Python 3 · reportlab · DejaVu fonts · pdf2image (preview)

Install:
    pip install reportlab pdf2image pillow --break-system-packages
    apt-get install -y poppler-utils
"""

import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER

# ─────────────────────────────────────────────
# Fonts — DejaVu only (Helvetica breaks accents)
# ─────────────────────────────────────────────
FONT_DIR = '/usr/share/fonts/truetype/dejavu'
pdfmetrics.registerFont(TTFont('N',   os.path.join(FONT_DIR, 'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('NB',  os.path.join(FONT_DIR, 'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFont(TTFont('NI',  os.path.join(FONT_DIR, 'DejaVuSans-Oblique.ttf')))
pdfmetrics.registerFont(TTFont('NBI', os.path.join(FONT_DIR, 'DejaVuSans-BoldOblique.ttf')))

# ─────────────────────────────────────────────
# Layout constants
# ─────────────────────────────────────────────
W, H  = A4          # 595.28 × 841.89 pt
LW    = 192         # left column width
GAP   = 14          # gap between columns
RX    = LW + GAP    # right column X start = 206
RW    = W - RX - 15 # right column width ≈ 374
LP    = 13          # left column inner padding
LTW   = LW - LP*2  # left text width = 166

# ─────────────────────────────────────────────
# Colours
# ─────────────────────────────────────────────
TEAL  = colors.HexColor('#2D8B7D')
WHITE = colors.white
BLACK = colors.HexColor('#1C1C1C')
DARK  = colors.HexColor('#2E2E2E')
GRAY  = colors.HexColor('#888888')
LGRAY = colors.HexColor('#CCCCCC')


# ─────────────────────────────────────────────
# Text utilities
# ─────────────────────────────────────────────

def wrap_text(c, text, font, size, max_w):
    """Split text into lines that fit within max_w."""
    words = text.split(' ')
    lines, cur = [], ''
    for w in words:
        test = (cur + ' ' + w).strip()
        if c.stringWidth(test, font, size) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(c, x, y, text, font='N', size=8.5,
                 color=None, max_w=None, leading=12):
    """Draw multi-line wrapped text; returns new y."""
    if color is None:
        color = WHITE
    if max_w is None:
        max_w = LTW
    for line in wrap_text(c, text, font, size, max_w):
        c.setFillColor(color)
        c.setFont(font, size)
        c.drawString(x, y, line)
        y -= leading
    return y


# ─────────────────────────────────────────────
# Smart name renderer (Règle n°3)
# ─────────────────────────────────────────────

def draw_name(c, prenom, nom, ry):
    """
    One line (centred, size 26) if it fits; else two lines (size 24).
    Returns updated ry.
    """
    SIZE_ONE = 26
    SIZE_TWO = 24
    full_w = c.stringWidth(prenom + '  ' + nom, 'NB', SIZE_ONE)
    c.setFillColor(TEAL)

    if full_w <= RW:
        c.setFont('NB', SIZE_ONE)
        c.drawCentredString(RX + RW / 2, ry, prenom + '  ' + nom)
        ry -= SIZE_ONE + 8
    else:
        c.setFont('NB', SIZE_TWO)
        c.drawString(RX, ry, prenom)
        ry -= SIZE_TWO + 4
        c.drawRightString(RX + RW, ry, nom)
        ry -= SIZE_TWO + 4

    return ry


# ─────────────────────────────────────────────
# Left-column helpers
# ─────────────────────────────────────────────

def l_section(c, y, label, fsize=9):
    """Rounded white box with teal centred label."""
    bh = 17
    c.setFillColor(WHITE)
    c.roundRect(LP, y - 3, LTW, bh, 4, fill=1, stroke=0)
    c.setFillColor(TEAL)
    c.setFont('NB', fsize)
    c.drawCentredString(LW / 2, y + 2, label)
    return y - bh - 8


def lrow(c, y, label, value, size=8.5):
    """Bold label + regular value on same line, white text."""
    lw = c.stringWidth(label, 'NB', size)
    c.setFillColor(WHITE)
    c.setFont('NB', size)
    c.drawString(LP, y, label)
    c.setFont('N', size)
    c.drawString(LP + lw, y, value)


def draw_photo(c, photo_path, pcx=None, pcy=None, pr=54):
    """Clip a square image to a circle on the left column."""
    from PIL import Image
    from reportlab.lib.utils import ImageReader

    if pcx is None:
        pcx = LW / 2
    if pcy is None:
        pcy = H - 78

    img = Image.open(photo_path).convert('RGBA')
    # Crop to square centre
    w_img, h_img = img.size
    short = min(w_img, h_img)
    left  = (w_img - short) // 2
    top   = (h_img - short) // 2
    img   = img.crop((left, top, left + short, top + short))
    tmp   = '_face_tmp.png'
    img.save(tmp)

    c.setFillColor(WHITE)
    c.circle(pcx, pcy, pr + 5, fill=1, stroke=0)

    img_r = ImageReader(tmp)
    c.saveState()
    path = c.beginPath()
    path.circle(pcx, pcy, pr)
    c.clipPath(path, stroke=0)
    c.drawImage(img_r, pcx - pr, pcy - pr, pr * 2, pr * 2,
                preserveAspectRatio=False, mask='auto')
    c.restoreState()
    os.remove(tmp)


def draw_initials(c, initials, pcx=None, pcy=None, pr=56):
    """Draw a circle with initials (no photo)."""
    if pcx is None:
        pcx = LW / 2
    if pcy is None:
        pcy = H - 82

    c.setFillColor(WHITE)
    c.circle(pcx, pcy, pr + 5, fill=1, stroke=0)
    c.setFillColor(colors.HexColor('#D6ECEA'))
    c.circle(pcx, pcy, pr, fill=1, stroke=0)
    c.setFillColor(TEAL)
    c.setFont('NB', 28)
    c.drawCentredString(pcx, pcy - 10, initials)


def draw_skill_bar(c, x, y, level, max_w=None, bar_h=5):
    """
    Draw a simple skill level bar (0.0–1.0).
    Background in translucent white, fill in white.
    """
    if max_w is None:
        max_w = LTW
    bg_color = colors.HexColor('#5AADA1')
    c.setFillColor(bg_color)
    c.roundRect(x, y, max_w, bar_h, 2, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.roundRect(x, y, max_w * max(0.0, min(1.0, level)), bar_h, 2, fill=1, stroke=0)


# ─────────────────────────────────────────────
# Right-column helpers
# ─────────────────────────────────────────────

def r_para(c, y, html, size=8.5, leading=13.5, color=None, align=TA_JUSTIFY):
    """Draw a Paragraph (Platypus) on the right column; returns new y."""
    if color is None:
        color = DARK
    style = ParagraphStyle(
        'rp',
        fontName='N',
        fontSize=size,
        textColor=color,
        leading=leading,
        alignment=align,
    )
    p = Paragraph(html, style)
    _, ph = p.wrap(RW, 9999)
    p.drawOn(c, RX, y - ph)
    return y - ph - 4


def r_section(c, y, label):
    """Full-width teal bar with white centred label."""
    bh = 18
    c.setFillColor(TEAL)
    c.rect(RX, y - 2, RW, bh, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont('NB', 9.5)
    c.drawCentredString(RX + RW / 2, y + 3, label)
    return y - bh - 10


def r_separator(c, y):
    """Thin light-gray horizontal line."""
    c.setStrokeColor(LGRAY)
    c.setLineWidth(0.5)
    c.line(RX, y, RX + RW, y)
    return y - 1


def r_job(c, y, title, date, company, missions):
    """
    One experience entry:
      - Title (bold black) + Date (italic gray, right-aligned)
      - Company (italic gray)
      - Bullet missions
    """
    c.setFillColor(BLACK)
    c.setFont('NB', 9.5)
    c.drawString(RX, y, title)
    c.setFillColor(GRAY)
    c.setFont('NI', 8.5)
    c.drawRightString(RX + RW, y, date)
    y -= 14

    c.setFillColor(GRAY)
    c.setFont('NI', 8.5)
    c.drawString(RX, y, company)
    y -= 14

    c.setFillColor(DARK)
    c.setFont('N', 8.5)
    c.drawString(RX, y, 'Missions principales :')
    y -= 13

    for m in missions:
        c.setFillColor(DARK)
        c.setFont('N', 8.5)
        c.drawString(RX + 5, y, '•')
        for line in wrap_text(c, m, 'N', 8.5, RW - 16):
            c.drawString(RX + 16, y, line)
            y -= 13
        y -= 1

    return y - 12


def r_formation(c, y, titre, date, sous_titre, detail=None):
    """One education entry."""
    c.setFillColor(BLACK)
    c.setFont('NB', 9.5)
    c.drawString(RX, y, titre)
    c.setFillColor(GRAY)
    c.setFont('NI', 8.5)
    c.drawRightString(RX + RW, y, date)
    y -= 14

    c.setFillColor(GRAY)
    c.setFont('NI', 8.5)
    c.drawString(RX, y, sous_titre)
    y -= 13

    if detail:
        y = draw_wrapped(c, RX, y, detail,
                         font='N', size=8.5, color=DARK, max_w=RW, leading=13)
    return y - 10


def r_certif(c, y, label, annee):
    """One certification bullet with right-aligned year."""
    c.setFillColor(DARK)
    c.setFont('N', 8.5)
    c.drawString(RX + 5, y, '•')
    c.drawString(RX + 16, y, label)
    c.setFillColor(GRAY)
    c.setFont('NI', 8.5)
    c.drawRightString(RX + RW, y, annee)
    return y - 15


# ─────────────────────────────────────────────
# Main builder
# ─────────────────────────────────────────────

def build_cv(data, output_path='cv.pdf', photo_path=None):
    """
    Build a two-column CV PDF.

    Parameters
    ----------
    data : dict
        All CV content — see sample_data() for the expected structure.
    output_path : str
        Destination PDF path.
    photo_path : str | None
        Path to a portrait image; if None, initials circle is used.
    """
    c = rl_canvas.Canvas(output_path, pagesize=A4)
    c.setTitle(data.get('pdf_title', 'CV'))

    # ── Left column background ─────────────────
    c.setFillColor(TEAL)
    c.rect(0, 0, LW, H, fill=1, stroke=0)

    # ── Photo or initials circle ───────────────
    if photo_path and os.path.exists(photo_path):
        draw_photo(c, photo_path)
        ly = H - 160
    else:
        draw_initials(c, data.get('initials', '??'))
        ly = H - 160

    # ── CONTACT ───────────────────────────────
    ly = l_section(c, ly, 'CONTACT')

    contact = data.get('contact', {})
    if contact.get('phone'):
        lrow(c, ly, 'Tél : ', contact['phone']); ly -= 14
    if contact.get('email'):
        lrow(c, ly, 'Email : ', contact['email']); ly -= 14
    if contact.get('address'):
        lines = contact['address'] if isinstance(contact['address'], list) else [contact['address']]
        lrow(c, ly, 'Adresse : ', lines[0]); ly -= 12
        for extra in lines[1:]:
            c.setFillColor(WHITE)
            c.setFont('N', 8.5)
            c.drawString(LP + 9, ly, extra); ly -= 14
        ly -= 2
    if contact.get('linkedin'):
        lrow(c, ly, 'LinkedIn : ', contact['linkedin']); ly -= 14
    if contact.get('permis'):
        lrow(c, ly, 'Permis : ', contact['permis']); ly -= 18

    # ── LANGUES ───────────────────────────────
    langues = data.get('langues', [])
    if langues:
        ly = l_section(c, ly, 'LANGUES')
        style = data.get('langues_style', 'inline')  # 'inline' or 'block'
        if style == 'block':
            for lang, niveau in langues:
                c.setFillColor(WHITE); c.setFont('NB', 8.5)
                c.drawString(LP, ly, lang); ly -= 12
                c.setFont('NI', 8); c.drawString(LP, ly, niveau); ly -= 13
            ly -= 3
        else:
            for lang, niveau in langues:
                lrow(c, ly, lang + ' : ', niveau); ly -= 14
            ly -= 4

    # ── COMPÉTENCES ───────────────────────────
    competences = data.get('competences', [])
    if competences:
        ly = l_section(c, ly, 'COMPÉTENCES')
        for label, desc in competences:
            c.setFillColor(WHITE); c.setFont('N', 8.5)
            c.drawString(LP, ly, '•')
            c.setFont('NB', 8.5); c.drawString(LP + 9, ly, label)
            ly -= 12
            ly = draw_wrapped(c, LP + 9, ly, desc,
                               font='N', size=8, color=WHITE,
                               max_w=LTW - 9, leading=11)
            ly -= 5

    # ── INTÉRÊTS ──────────────────────────────
    interets = data.get('interets', [])
    if interets:
        ly = l_section(c, ly, 'INTÉRÊTS')
        for item in interets:
            c.setFillColor(WHITE); c.setFont('N', 8.5)
            c.drawString(LP, ly, '•  ' + item); ly -= 14

    # ══════════════════════════════════════════
    # Right column
    # ══════════════════════════════════════════
    ry = H - 20

    # ── Name ──────────────────────────────────
    ry = draw_name(c, data['prenom'], data['nom'], ry)
    ry -= 6

    # ── Subtitle ──────────────────────────────
    if data.get('sous_titre'):
        c.setFillColor(BLACK)
        c.setFont('NB', 10.5)
        c.drawCentredString(RX + RW / 2, ry, data['sous_titre'])
        ry -= 12

    # ── Separator ─────────────────────────────
    ry = r_separator(c, ry)
    ry -= 10

    # ── Summary paragraphs ────────────────────
    for para in data.get('resume', []):
        ry = r_para(c, ry, para)
    ry -= 10

    # ── EXPÉRIENCES ───────────────────────────
    experiences = data.get('experiences', [])
    if experiences:
        ry = r_section(c, ry, 'EXPÉRIENCES PROFESSIONNELLES')
        for job in experiences:
            ry = r_job(c, ry,
                       job['titre'],
                       job['date'],
                       job['entreprise'],
                       job['missions'])

    # ── FORMATION ─────────────────────────────
    formations = data.get('formations', [])
    if formations:
        ry = r_section(c, ry, 'FORMATION')
        for f in formations:
            ry = r_formation(c, ry,
                             f['titre'],
                             f['date'],
                             f['sous_titre'],
                             f.get('detail'))

    # ── CERTIFICATIONS ────────────────────────
    certifs = data.get('certifications', [])
    if certifs:
        ry = r_section(c, ry, 'CERTIFICATIONS')
        for label, annee in certifs:
            ry = r_certif(c, ry, label, annee)

    c.save()
    print(f'PDF generated → {output_path}')
    return output_path


# ─────────────────────────────────────────────
# Preview helper
# ─────────────────────────────────────────────

def preview(pdf_path, out_png='preview.png', dpi=150):
    """Convert first page of PDF to PNG for quick visual check."""
    try:
        from pdf2image import convert_from_path
        imgs = convert_from_path(pdf_path, dpi=dpi)
        imgs[0].save(out_png)
        print(f'Preview saved → {out_png}')
        return out_png
    except Exception as e:
        print(f'Preview skipped ({e})')
        return None


# ─────────────────────────────────────────────
# Sample data — Thomas Moreau (demo)
# ─────────────────────────────────────────────

def sample_data():
    return {
        'pdf_title':  'CV Thomas Moreau',
        'prenom':     'THOMAS',
        'nom':        'MOREAU',
        'initials':   'TM',
        'sous_titre': 'Développeur Full-Stack · Chef de Projet Digital',

        'contact': {
            'phone':   '+33 6 45 67 89 12',
            'email':   't.moreau@gmail.com',
            'address': ['8 avenue Gambetta,', '75020 Paris'],
            'linkedin': 'in/thomas-moreau',
            'permis':  'B – véhiculé',
        },

        'langues_style': 'block',
        'langues': [
            ('Français',  'Langue maternelle'),
            ('Anglais',   'Courant (C1)'),
            ('Espagnol',  'Intermédiaire (B1)'),
        ],

        'competences': [
            ('Développement web :',  'Python, Django, JavaScript, React, REST API'),
            ('Bases de données :',   'PostgreSQL, MySQL, MongoDB'),
            ('Cloud & DevOps :',     'Docker, AWS, CI/CD, Git, Linux'),
            ('Gestion de projet :', 'Scrum, Jira, Confluence'),
            ('Data :',               'Pandas, SQL avancé, Power BI'),
        ],

        'interets': [
            'Photographie urbaine',
            'Randonnée',
            "Jeux d'échecs",
            'Veille technologique',
        ],

        'resume': [
            ("Développeur Full-Stack avec 6 ans d'expérience en conception et déploiement "
             "d'applications web robustes. Maîtrise de Python/Django côté back-end et "
             "React côté front-end, avec une forte culture DevOps (Docker, AWS, CI/CD)."),
            ("Disponible immédiatement pour un poste en CDI à Paris ou en télétravail. "
             "Curieux, rigoureux et passionné par la qualité logicielle."),
        ],

        'experiences': [
            {
                'titre':      'Lead Développeur Full-Stack',
                'date':       'Jan 2022 – présent',
                'entreprise': 'DataSoft Solutions – Paris (75)',
                'missions': [
                    "Pilotage technique d'une équipe de 5 développeurs sur une plateforme SaaS B2B.",
                    'Conception et développement de micro-services Python/Django (REST API).',
                    'Migration de l\'infrastructure vers AWS (EC2, S3, RDS) avec réduction des coûts de 30 %.',
                    'Mise en place du pipeline CI/CD (GitHub Actions + Docker + ArgoCD).',
                ],
            },
            {
                'titre':      'Développeur Full-Stack',
                'date':       'Mar 2019 – Déc 2021',
                'entreprise': 'AgenceWeb&Co – Lyon (69)',
                'missions': [
                    'Développement de sites e-commerce sous Django + React pour 12 clients.',
                    'Intégration de passerelles de paiement (Stripe, PayPal).',
                    'Optimisation des performances (Lighthouse score +40 pts en moyenne).',
                ],
            },
            {
                'titre':      'Développeur Web Junior',
                'date':       'Sep 2017 – Fév 2019',
                'entreprise': 'StartupFactory – Bordeaux (33)',
                'missions': [
                    'Création d\'interfaces utilisateur responsive (HTML5, CSS3, JavaScript).',
                    'Maintenance et évolution d\'un CRM interne (Flask + PostgreSQL).',
                ],
            },
        ],

        'formations': [
            {
                'titre':      'Master Informatique – Génie Logiciel',
                'date':       '2015 – 2017',
                'sous_titre': 'Université Paul Sabatier – Toulouse III',
                'detail':     'Spécialisation Architecture Logicielle & Systèmes Distribués.',
            },
            {
                'titre':      'Licence Informatique',
                'date':       '2012 – 2015',
                'sous_titre': 'Université de Bordeaux',
            },
        ],

        'certifications': [
            ('AWS Certified Solutions Architect – Associate',  '2023'),
            ('Google Professional Cloud Developer',            '2022'),
            ('Certified Scrum Master (CSM) – Scrum Alliance',  '2021'),
        ],
    }


# ─────────────────────────────────────────────
# CLI entry point
# ─────────────────────────────────────────────

if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Generate a two-column PDF CV.')
    parser.add_argument('--output', '-o', default='cv_thomas_moreau.pdf',
                        help='Output PDF path (default: cv_thomas_moreau.pdf)')
    parser.add_argument('--photo', '-p', default=None,
                        help='Path to portrait photo (optional)')
    parser.add_argument('--preview', action='store_true',
                        help='Also generate a PNG preview (requires pdf2image + poppler)')
    args = parser.parse_args()

    data = sample_data()
    pdf  = build_cv(data, output_path=args.output, photo_path=args.photo)

    if args.preview:
        preview(pdf)
