"""Extract rows for smart meter codes from RDI 'Overzicht afgekeurde elektriciteitsmeters' PDFs.

Usage:
    python scripts/extract_rdi.py OUT.csv EDITION=PDF [EDITION=PDF ...]

EDITION is the 'Versie' date printed on the cover of the PDF (YYYY-MM-DD).
Only rows whose meter code appears in dsmr-e-meters.csv are written.
Requires: pdfplumber (see scripts/requirements.txt).
"""
import csv
import re
import sys
from pathlib import Path

import pdfplumber

ROOT = Path(__file__).resolve().parent.parent
CODES = {r['Meter code'] for r in csv.DictReader(open(ROOT / 'dsmr-e-meters.csv', encoding='utf-8'))}

# Longest names first, so 'Stedin Zeeland' wins over 'Stedin'.
DSOS = sorted([
    'Anexo', 'Coteq', 'Enexis', 'Fudura', 'Het Meetbedrijf', 'Innax', 'Kenter', 'Liander',
    'Rendo', 'Stedin Zeeland', 'Stedin', 'Westland Infra', 'Enduris', 'Delta', 'Cogas', 'Endinet',
], key=len, reverse=True)

# '<type> <bouwjaar>?<Nee|Ja> <revisiejaar>? <afkeurjaar>? <verwijderjaar>?'
TAIL = re.compile(r'^(?P<mt>.*?)\s*(?P<by>\d{4})?\s*(?P<rev>Nee|Ja)(?:\s+(?P<y1>\d{4}))?(?:\s+(?P<y2>\d{4}))?(?:\s+(?P<y3>\d{4}))?\s*$')


def rows_from_pdf(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            # Table detection is incomplete in some editions, so read both table rows and
            # plain text lines; duplicates are removed after parsing.
            lines = [' '.join((c or '').replace('\n', ' ').strip() for c in cells)
                     for table in page.extract_tables() for cells in table]
            lines += (page.extract_text() or '').splitlines()
            for text in lines:
                text = re.sub(r'\s+', ' ', text).strip()
                if text:
                    yield page.page_number, text


def parse(text):
    dso = next((d for d in DSOS if text.startswith(d + ' ')), None)
    if not dso:
        return None
    rest = text[len(dso) + 1:]
    code, _, rest = rest.partition(' ')
    if code not in CODES:
        return None
    m = TAIL.match(rest)
    if not m:
        return dict(dso=dso, meter_code=code, raw=text)
    years = [y for y in (m['y1'], m['y2'], m['y3']) if y]
    # With revisie=Ja, three years means revisiejaar + afkeurjaar + verwijderjaar.
    rev_year = years.pop(0) if m['rev'] == 'Ja' and len(years) == 3 else ''
    rejected, removal = (years + ['', ''])[:2]
    return dict(dso=dso, meter_code=code, manufacturer_type=m['mt'], build_year=m['by'] or '',
                revision=m['rev'], revision_year=rev_year, rejection_year=rejected,
                removal_year=removal, raw=text)


def main():
    out, *pairs = sys.argv[1:]
    fields = ['rdi_edition', 'dso', 'meter_code', 'manufacturer_type', 'build_year', 'revision',
              'revision_year', 'rejection_year', 'removal_year', 'page', 'raw']
    seen, result = set(), []
    for pair in pairs:
        edition, _, pdf_path = pair.partition('=')
        for page, text in rows_from_pdf(pdf_path):
            row = parse(text)
            if not row:
                continue
            key = (edition, row['dso'], row['meter_code'], row.get('build_year'), row.get('revision'),
                   row.get('revision_year'), row.get('rejection_year'), row.get('removal_year'))
            if key in seen:
                continue
            seen.add(key)
            result.append({'rdi_edition': edition, 'page': page, **row})
    result.sort(key=lambda r: (r['meter_code'], r['rdi_edition'], r['dso'], r.get('build_year', '')))
    with open(out, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction='ignore')
        w.writeheader()
        w.writerows(result)
    print(f'{len(result)} rows written to {out}')


if __name__ == '__main__':
    main()
