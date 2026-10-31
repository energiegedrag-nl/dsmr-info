"""Extract smart meter populations from Netbeheer Nederland 'Populatiebesluit kWh-meters' PDFs.

Usage:
    python scripts/extract_populatiebesluit.py OUT.csv PDF [PDF ...]

Two kinds of rows are written, for meter codes that appear in dsmr-e-meters.csv:
  * populatiebeoordeling: result of the statistical sample check of a population
    (Goedgekeurd / Afgekeurd adm / Afgekeurd metr / Niet beoordeelbaar), incl. population size;
  * saneersessie: populations that DSOs decided to remove (landelijk / gedeeltelijk te saneren)
    ahead of the next control year.
Works for control year 2017 onwards; the 2015 and 2016 reports use a different layout
(and contain no E-codes).
Requires: pdfplumber (see scripts/requirements.txt).
"""
import csv
import os
import re
import sys
from pathlib import Path

import pdfplumber

ROOT = Path(__file__).resolve().parent.parent
CODES = {r['Meter code'] for r in csv.DictReader(open(ROOT / 'dsmr-e-meters.csv', encoding='utf-8'))}

POP = re.compile(r'^(?P<nr>\d{4}) (?P<pid>\d{3}S(?P<ph>[13])-\d{1,3}-(?P<y1>\d{4})-(?P<y2>\d{4})(?P<rev>R?))\s+(?P<rest>.*)$')
SAN = re.compile(r'^(?P<nr>\d{4}) (?P<mf>.+?) S(?P<ph>[13]) (?P<codes>(?:[A-Z0-9]{4,5} )+)(?P<yr>\d{4}(?: ?- ?\d{4})?) (?P<rev>Nee|Ja)\b')
RES = re.compile(r'(Goedgekeurd|Afgekeurd adm\.?|Afgekeurd metr\.?|Niet beoordeelbaar)\s*$')
SIZE = re.compile(r'\b(?:Nee|Ja) \d+ (\d{1,3}(?:\.\d{3})*)\b')
FIELDS = ['control_year', 'report_date', 'source', 'page', 'kind', 'population_nr', 'population_id',
          'phases', 'build_year_from', 'build_year_to', 'revision', 'meter_codes', 'population_size', 'result']
MONTHS = 'januari februari maart april mei juni juli augustus september oktober november december'.split()


def pdf_lines(path):
    with pdfplumber.open(path) as pdf:
        return [(pg.page_number, l) for pg in pdf.pages for l in (pg.extract_text() or '').splitlines()]


def parse(path):
    lines = pdf_lines(path)
    head = '\n'.join(l for _, l in lines[:80])
    control_year = re.search(r'controlejaar (\d{4})', head, re.I).group(1)
    d = re.search(r'(\d{1,2}) (' + '|'.join(MONTHS) + r') (20\d{2})', head)
    report_date = f'{d[3]}-{MONTHS.index(d[2]) + 1:02d}-{int(d[1]):02d}' if d else ''
    base = dict(control_year=control_year, report_date=report_date, source=os.path.basename(path))
    section, rows = '', []
    for i, (page, l) in enumerate(lines):
        if 'Landelijk te saneren' in l:
            section = 'landelijk te saneren'
        elif 'Gedeeltelijk te saneren' in l:
            section = 'gedeeltelijk te saneren'
        elif re.search(r'Bijlage I[IV]', l):
            section = ''
        m = POP.match(l)
        if m:
            codes = [t for t in m['rest'].split() if t in CODES]
            if not codes:
                continue
            res = RES.search(l) or next((r for _, n in lines[i + 1:i + 3] if (r := RES.search(n))), None)
            size = SIZE.search(l)
            rows.append(dict(base, page=page, kind='populatiebeoordeling', population_nr=m['nr'],
                             population_id=m['pid'], phases=m['ph'], build_year_from=m['y1'],
                             build_year_to=m['y2'], revision='Ja' if m['rev'] else 'Nee',
                             meter_codes=' '.join(codes),
                             population_size=size[1].replace('.', '') if size else '',
                             result=res[1].rstrip('.') if res else ''))
            continue
        m = SAN.match(l)
        if m and section:
            codes = [t for t in m['codes'].split() if t in CODES]
            if not codes:
                continue
            y1, _, y2 = re.sub(r'\s', '', m['yr']).partition('-')
            rows.append(dict(base, page=page, kind='saneersessie', population_nr=m['nr'], population_id='',
                             phases=m['ph'], build_year_from=y1, build_year_to=y2 or y1, revision=m['rev'],
                             meter_codes=' '.join(codes), population_size='', result=section))
    return rows


def main():
    out, *pdfs = sys.argv[1:]
    rows = [r for p in pdfs for r in parse(p)]
    # The same population is listed in several appendices; keep one row per population and outcome,
    # preferring the row that carries a result.
    with_result = {(r['control_year'], r['population_nr']) for r in rows if r['result']}
    seen, uniq = set(), []
    for r in rows:
        if not r['result'] and (r['control_year'], r['population_nr']) in with_result:
            continue
        key = (r['control_year'], r['kind'], r['population_nr'], r['meter_codes'], r['build_year_from'], r['result'])
        if key not in seen:
            seen.add(key)
            uniq.append(r)
    uniq.sort(key=lambda r: (r['meter_codes'], r['control_year'], r['build_year_from'], r['kind']))
    with open(out, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(uniq)
    print(f'{len(uniq)} rows written to {out}')


if __name__ == '__main__':
    main()
