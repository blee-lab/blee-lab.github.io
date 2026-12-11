# -*- coding: utf-8 -*-
"""Parse pubs_data.py into structured records shared by the jemdoc and al-folio generators."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pubs_data as D

MONTHS = {'Jan.': 1, 'Feb.': 2, 'Mar.': 3, 'Apr.': 4, 'May': 5, 'Jun.': 6, 'Jul.': 7,
          'Aug.': 8, 'Sep.': 9, 'Oct.': 10, 'Nov.': 11, 'Dec.': 12, '': 0}


def _lines(block):
    return [l.strip() for l in block.strip().splitlines() if l.strip()]


def _split(line, n):
    parts = [p.strip() for p in line.split('|')]
    if len(parts) < n:
        parts += [''] * (n - len(parts))
    if len(parts) != n:
        raise ValueError(f'expected {n} fields, got {len(parts)}: {line[:80]}')
    return parts


def journals():
    out = []
    for i, l in enumerate(_lines(D.JOURNALS)):
        a, t, v, vol, no, pg, mon, yr, doi, abbr, tags, flags = _split(l, 12)
        if mon not in MONTHS:
            raise ValueError(f'bad month {mon!r} in {t}')
        out.append(dict(kind='journal', authors=a, title=t, venue=v, volume=vol, number=no,
                        pages=pg, month=mon, year=int(yr), doi=doi, abbr=abbr,
                        tags=[x for x in tags.split(',') if x], flags=[x for x in flags.split(',') if x],
                        order=i))
    return out


def books():
    out = []
    for l in _lines(D.BOOKS):
        a, t, book, pub, yr, ident = _split(l, 6)
        doi = ident[4:] if ident.startswith('doi:') else ''
        isbn = ident[5:] if ident.startswith('isbn:') else ''
        out.append(dict(kind='book', authors=a, title=t, booktitle=book, publisher=pub, year=int(yr),
                        doi=doi, isbn=isbn))
    return out


def confs():
    out = []
    for l in _lines(D.CONFS):
        a, t, conf, loc, mon, yr, pg, doi, note = _split(l, 9)
        out.append(dict(kind='conf', authors=a, title=t, venue=conf, location=loc, month=mon,
                        year=int(yr), pages=pg, doi=doi, note=note))
    return out


def plain(block):
    return _lines(block)


def author_list(a):
    """'B. M. Lee*, H. Yang' -> [('B. M. Lee', True), ('H. Yang', False)]"""
    res = []
    for name in [x.strip() for x in a.split(',')]:
        if name == 'et al.':
            continue
        corr = name.endswith('*')
        res.append((name.rstrip('*').strip(), corr))
    return res


def is_me(name):
    return name.replace(' ', '') in ('B.M.Lee', 'ByungMooLee')


def authorship(J):
    """Journal articles by authorship, each counted once: sole, first (including first + corresponding),
    corresponding, and co-author. Corresponding authorship comes from the * marks."""
    c = dict(sole=0, first=0, firstcorr=0, corr=0, co=0)
    for j in J:
        al = author_list(j['authors'])
        k, corr = [(i, cr) for i, (n, cr) in enumerate(al) if is_me(n)][0]
        if len(al) == 1:
            c['sole'] += 1
        elif k == 0:
            c['first'] += 1
            c['firstcorr'] += corr
        elif corr:
            c['corr'] += 1
        else:
            c['co'] += 1
    return c


if __name__ == '__main__':
    J, B, C = journals(), books(), confs()
    print('journals', len(J), 'books', len(B), 'confs', len(C),
          'domestic', len(plain(D.DOMESTIC)), 'US', len(plain(D.PATENTS_US)),
          'US app', len(plain(D.PATENTS_US_APP)), 'KR', len(plain(D.PATENTS_KR)),
          'standards', len(plain(D.STANDARDS)))
    print('selected', [j['abbr'] + str(j['year']) for j in J if 'sel' in j['flags']])
    print('no doi', [j['title'][:40] for j in J if not j['doi']])
    from collections import Counter
    print(Counter(t for j in J for t in j['tags']))
    firstcorr = sum(1 for j in J if any(is_me(n) and (k == 0 or c) for k, (n, c) in enumerate(author_list(j['authors']))))
    print('first-or-corresponding:', firstcorr)
    yrs = Counter(j['year'] for j in J)
    print(sorted(yrs.items()))
