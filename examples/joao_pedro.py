# -*- coding: utf-8 -*-
"""
Example: João-Pedro Mendes Pereira — long name, forces 2-line layout.
Run: python examples/joao_pedro.py
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from cv_generator import build_cv, preview

data = {
    'pdf_title':  'CV João-Pedro Mendes Pereira',
    'prenom':     'JOÃO-PEDRO',
    'nom':        'MENDES PEREIRA',
    'initials':   'JP',
    'sous_titre': 'Ingénieur Data · Architecte Cloud',

    'contact': {
        'phone':    '+351 91 234 56 78',
        'email':    'jp.mendes@email.com',
        'address':  ['Rua das Flores 42,', '1200-192 Lisbonne, Portugal'],
        'linkedin': 'in/jp-mendes-pereira',
        'permis':   'B',
    },

    'langues_style': 'inline',
    'langues': [
        ('Portugais',  'Langue maternelle'),
        ('Français',   'Courant (C1)'),
        ('Anglais',    'Courant (B2)'),
        ('Espagnol',   'Notions (A2)'),
    ],

    'competences': [
        ('Data Engineering :',  'Spark, Kafka, Airflow, dbt, Hadoop'),
        ('Cloud :',             'AWS (Glue, Redshift, S3), GCP (BigQuery)'),
        ('Langages :',          'Python, Scala, SQL, Bash'),
        ('Outils :',            'Docker, Kubernetes, Terraform, Git'),
        ('Visualisation :',     'Tableau, Power BI, Metabase'),
    ],

    'interets': [
        'Football',
        'Surf',
        'Open-source contributions',
        'Astronomie',
    ],

    'resume': [
        ("Ingénieur Data avec 7 ans d'expérience dans la conception de pipelines de données "
         "à grande échelle. Expertise reconnue sur les écosystèmes AWS et GCP, avec une "
         "appétence marquée pour l'automatisation et l'optimisation des coûts cloud."),
        ("Bilingue français-portugais. Ouvert aux opportunités en Europe ou en remote."),
    ],

    'experiences': [
        {
            'titre':      'Senior Data Engineer',
            'date':       'Avr 2021 – présent',
            'entreprise': 'NovaTech Analytics – Paris (75)',
            'missions': [
                'Conception d\'un data lake sur AWS (S3 + Glue + Redshift) pour 500 Go/jour.',
                'Orchestration de 80+ pipelines Airflow en production.',
                'Réduction des coûts d\'ingestion de 45 % par optimisation Spark.',
                'Mentorat de 3 data engineers juniors.',
            ],
        },
        {
            'titre':      'Data Engineer',
            'date':       'Jan 2018 – Mar 2021',
            'entreprise': 'Grupo Sonae – Porto, Portugal',
            'missions': [
                'Développement de pipelines ETL Python pour 12 sources hétérogènes.',
                'Migration d\'entrepôts de données Oracle vers BigQuery.',
                'Mise en place de tests de qualité de données (Great Expectations).',
            ],
        },
    ],

    'formations': [
        {
            'titre':      'Master Big Data & Cloud Computing',
            'date':       '2015 – 2017',
            'sous_titre': 'ISCTE – Instituto Universitário de Lisboa',
        },
        {
            'titre':      'Licence Informatique',
            'date':       '2012 – 2015',
            'sous_titre': 'Universidade do Porto',
        },
    ],

    'certifications': [
        ('AWS Certified Data Analytics – Specialty',          '2023'),
        ('Google Professional Data Engineer',                  '2022'),
        ('Databricks Certified Associate Developer for Apache Spark', '2021'),
    ],
}

if __name__ == '__main__':
    pdf = build_cv(data, output_path='cv_joao_pedro.pdf')
    preview(pdf)
