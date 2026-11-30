"""Record the root's actual late arithmetic primary-locus reading."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parent
entries = [
    {
        'author': 'Henri Darmon',
        'title': 'Cycles on modular varieties and rational points on elliptic curves, 31 July 2009',
        'url': 'https://www.math.mcgill.ca/darmon/pub/Articles/Expository/13.Oberwolfach/paper.pdf',
        'local_input': 'scratch_checks/paper_i_a_primaries/Darmon_Oberwolfach_2009.pdf',
        'expected_sha256': 'c9eff395aabcbe1237bb2add9d152655b68f4209b7eae342aa5600c8b653292d',
        'root_actual_scope': 'Section 3, Assumption 3.1 and the exact Hecke character and normalized weight-two theta series, printed/PDF pp4-5; modularity statement on p2. The author PDF was opened and these exact loci were read.',
        'used_for': 'PI-IA08-A comparison of the precise primary citation in the printed argument',
    },
    {
        'author': 'William A. Stein',
        'title': 'Modular Forms: A Computational Approach',
        'url': 'https://wstein.org/books/modform/stein-modform.pdf',
        'local_input': 'scratch_checks/paper_i_a_primaries/Stein_modform.pdf',
        'expected_sha256': 'b50e81d48d2fb794948414fee625d1d3ca19c191a87430ca38c8713c8f466b75',
        'root_actual_scope': 'Theorem 9.18, printed p171/PDF p185; section 10.7 and Algorithm 10.12, printed pp187-188/PDF pp201-202. Opened author PDF and read the cited theorem and algorithm loci, including the curve/newform conductor correspondence.',
        'used_for': 'PI-IA08-A exact curve coefficient and finite equality-bound comparison',
    },
    {
        'author': 'Andrew Sutherland',
        'title': '18.783 Fall 2023, Lecture 20: The Hilbert class polynomial',
        'url': 'https://math.mit.edu/classes/18.783/2023/LectureNotes20.pdf',
        'local_input': 'scratch_checks/paper_i_a_primaries/Sutherland_Lecture20_CM.pdf',
        'expected_sha256': 'e810087d556c2d0e1adc5905e635895fdab6ff0ee50467c3a2ab9b4de101455b',
        'root_actual_scope': 'Section 20.3, printed/PDF pp5-6: the exact ideal-class action on CM tori, its cardinality, and Theorem 20.12 with its integrality proof. The checker separately records its own pp5-7 reading.',
        'used_for': 'PI-000Z-A CM period identification; completion/admission remains in its separate gate receipts',
    },
]
for entry in entries:
    data = (ROOT/entry['local_input']).read_bytes()
    entry['sha256'] = hashlib.sha256(data).hexdigest()
    assert entry['sha256'] == entry.pop('expected_sha256')
    entry['bytes'] = len(data)
receipt = {
    'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'primary_readings': entries,
    'additional_discovery_opening': {
        'url': 'https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec20.pdf',
        'scope': 'Root also opened Theorem 20.12 on printed/PDF p6 of the Fall 2025 edition during source discovery. The checker independently selected and hashed the Fall 2023 edition above.',
        'access_kind': 'Web primary PDF retrieval and page-6 screenshot; no locally downloaded byte hash claimed for this unused edition',
    },
    'mathematical_events_created': 0,
    'raw_sources_packaged': False,
}
(OUT/'code/final_arithmetic_primary_review.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(receipt, indent=2))
