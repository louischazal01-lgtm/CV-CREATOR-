# -*- coding: utf-8 -*-
"""
Example: Alexandre Laurent — medium-length name, one-line layout.
Run: python examples/alexandre_laurent.py
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from cv_generator import build_cv, preview

data = {
    'pdf_title':  'CV Alexandre Laurent',
    'prenom':     'ALEXANDRE',
    'nom':        'LAURENT',
    'initials':   'AL',
    'sous_titre': 'Responsable Marketing Digital · Growth Hacker',

    'contact': {
        'phone':    '+33 6 12 34 56 78',
        'email':    'a.laurent@proton.me',
        'address':  ['14 rue Oberkampf,', '75011 Paris'],
        'linkedin': 'in/alexandre-laurent-mkt',
        'permis':   'B – véhiculé',
    },

    'langues_style': 'inline',
    'langues': [
        ('Français :',   'Langue maternelle'),
        ('Anglais :',    'Courant (C1)'),
        ('Espagnol :',   'Notions (B1)'),
    ],

    'competences': [
        ('SEO / SEA :',      'Google Ads, SEMrush, Ahrefs, Search Console'),
        ('Social Media :',   'Meta Ads, LinkedIn Ads, TikTok Ads'),
        ('Analytics :',      'GA4, Looker Studio, Amplitude, Mixpanel'),
        ('CRM & Email :',    'HubSpot, Mailchimp, Brevo'),
        ('No-code :',        'Webflow, Notion, Zapier, Make'),
    ],

    'interets': [
        'Cyclisme urbain',
        'Podcast entrepreneuriat',
        'Cuisine asiatique',
        'Bénévolat numérique',
    ],

    'resume': [
        ("Responsable Marketing Digital avec 5 ans d'expérience en B2B et B2C. "
         "Spécialisé dans l'acquisition payante et l'optimisation de tunnels de conversion, "
         "j'ai généré +2 M€ de CA additionnel sur les 3 dernières années."),
        ("Je recherche un poste de Head of Growth dans une scale-up ambitieuse, "
         "idéalement dans le SaaS ou la FinTech."),
    ],

    'experiences': [
        {
            'titre':      'Responsable Marketing Digital',
            'date':       'Juin 2021 – présent',
            'entreprise': 'FinPulse (FinTech) – Paris (75)',
            'missions': [
                'Gestion d\'un budget media de 800 k€/an sur Google Ads et Meta Ads.',
                'Optimisation du tunnel d\'acquisition (CPA réduit de 38 %).',
                'Lancement de 3 campagnes de co-branding avec partenaires bancaires.',
                'Management d\'une équipe de 2 content managers et 1 SEO.',
            ],
        },
        {
            'titre':      'Growth Manager',
            'date':       'Sep 2019 – Mai 2021',
            'entreprise': 'Lexi (LegalTech) – Paris (75)',
            'missions': [
                'Déploiement de la stratégie d\'inbound marketing (blog, webinaires, ebooks).',
                'Croissance du trafic organique de 0 à 45 000 visites/mois en 18 mois.',
                'Mise en place du CRM HubSpot et scoring lead.',
            ],
        },
    ],

    'formations': [
        {
            'titre':      'MBA Marketing & Digital',
            'date':       '2017 – 2019',
            'sous_titre': 'ESCP Business School – Paris',
        },
        {
            'titre':      'Licence Économie-Gestion',
            'date':       '2014 – 2017',
            'sous_titre': 'Université Paris-Dauphine',
        },
    ],

    'certifications': [
        ('Google Ads Search Certification',                    '2024'),
        ('HubSpot Marketing Hub Certification',                '2023'),
        ('Meta Certified Digital Marketing Associate',         '2022'),
    ],
}

if __name__ == '__main__':
    pdf = build_cv(data, output_path='cv_alexandre_laurent.pdf')
    preview(pdf)
