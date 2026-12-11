#!/usr/bin/env python3
"""Build the jemdoc+MathJax homepage.

1. Generates the publication snippets in src/ from tools/pubs_data.py
   (src/_selected.jemdoc, src/_rep_*.jemdoc, src/publications.jemdoc, src/patents.jemdoc).
2. Runs jemdoc on every page in src/ and writes the HTML files to the site root.

Usage (from anywhere):   python3 tools/build.py
To add a paper: add one line at the top of JOURNALS in tools/pubs_data.py, then rebuild.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'src')
sys.path.insert(0, HERE)
import pubs as P          # noqa: E402
import pubs_data as D     # noqa: E402

PAGES = ['index', 'research', 'publications', 'patents', 'projects', 'teaching', 'members', 'cv']
TOP_VENUES = {'COMST', 'ComMag', 'TMC'}

# Representative papers per research thrust (by DOI), shown on research.html
REPRESENTATIVE = {
    'mimo': ['10.1109/TCE.2026.3663562', '10.1109/TGCN.2025.3548634', '10.1109/TMC.2024.3486712',
             '10.1109/TCCN.2024.3392739', '10.1109/TMC.2023.3298577', '10.1109/JIOT.2021.3112195',
             '10.1109/TII.2017.2787988'],
    'wave': ['10.1109/MCOM.001.2500329', '10.1109/TII.2018.2803118', '10.1007/s00034-012-9512-0',
             '10.1016/j.dsp.2009.06.025', '10.1007/s00034-004-0901-x'],
    'quantum': ['10.1109/COMST.2025.3632908', '10.1109/COMST.2025.3638435'],
    'uav': ['10.1109/TVT.2024.3521000', '10.1109/ACCESS.2025.3586594', '10.23919/JCN.2025.000090',
            '10.1109/ACCESS.2024.3385860', '10.1109/ACCESS.2022.3149054', '10.3390/math10203840'],
    'underwater': ['10.1109/JIOT.2021.3073197', '10.1109/ACCESS.2025.3609457', '10.1109/ACCESS.2025.3606016',
                   '10.1109/JSEN.2025.3540073', '10.1109/ACCESS.2024.3353382', '10.3390/s23177321',
                   '10.1007/s11277-020-07817-x'],
    'ai': ['10.1109/JIOT.2026.3733353', '10.1109/TGCN.2025.3574278', '10.23919/JCN.2025.000099',
           '10.1109/ACCESS.2025.3637036', '10.1109/LCOMM.2025.3578081', '10.1109/JIOT.2024.3397302',
           '10.1109/ACCESS.2024.3501363', '10.1109/ACCESS.2023.3238995'],
}


def jesc(s):
    """Escape characters that jemdoc would otherwise treat as markup."""
    out = []
    for ch in s:
        out.append('\\' + ch if ch in '\\*/+~#[]_%$`' else ch)
    s = ''.join(out)
    return s.replace('--', '-\\-').replace('...', '\\...')


def raw(html):
    return '{{' + html + '}}'


def fmt_authors(a):
    names = []
    for name, corr in P.author_list(a):
        n = raw('<span class="me">%s</span>' % name) if P.is_me(name) else jesc(name)
        names.append(n + ('\\*' if corr else ''))
    if len(names) > 2:
        return ', '.join(names[:-1]) + ', and ' + names[-1]
    if len(names) == 2:
        return names[0] + ' and ' + names[1]
    return names[0]


def doi_link(doi):
    return raw('<a class="doi" href="https://doi.org/%s" target="_blank" rel="noopener">[DOI]</a>' % doi) if doi else ''


def badge(text, cls=''):
    return raw('<span class="badge%s">%s</span>' % ((' ' + cls) if cls else '', text))


def journal_line(j, num):
    parts = []
    if j['volume']:
        parts.append('vol. %s' % j['volume'])
    if j['number']:
        parts.append('no. %s' % j['number'])
    pg = j['pages']
    if pg == 'early access':
        parts.append('early access')
    elif '–' in pg:
        parts.append('pp. %s' % pg)
    elif pg:
        parts.append('Art. no. %s' % pg)
    date = ('%s %d' % (j['month'], j['year'])) if j['month'] else str(j['year'])
    parts.append(date)
    badges = badge(j['abbr'], 'top' if j['abbr'] in TOP_VENUES else '')
    if 'survey' in j['flags']:
        badges += ' ' + badge('Survey', 'kind')
    if 'mag' in j['flags']:
        badges += ' ' + badge('Magazine', 'kind')
    return ('- %s %s, “%s,” /%s/, %s. %s %s' % (
        raw('<span class="pubid">[J%d]</span>' % num), fmt_authors(j['authors']), jesc(j['title']),
        jesc(j['venue']), ', '.join(parts), badges, doi_link(j['doi']))).rstrip()


def short_line(j, num):
    """Compact form used in the research-thrust lists."""
    date = ('%s %d' % (j['month'], j['year'])) if j['month'] else str(j['year'])
    return '- %s, “%s,” /%s/, %s. %s %s' % (fmt_authors(j['authors']), jesc(j['title']), jesc(j['venue']),
                                            date, badge(j['abbr'], 'top' if j['abbr'] in TOP_VENUES else ''),
                                            doi_link(j['doi']))


def conf_line(c, num):
    bits = ['in /Proc. %s/' % jesc(c['venue'])]
    if c['location']:
        bits.append(jesc(c['location']))
    bits.append(('%s %d' % (c['month'], c['year'])) if c['month'] else str(c['year']))
    if c['pages']:
        bits.append('pp. %s' % c['pages'])
    note = (' (%s)' % c['note']) if c['note'] else ''
    return '- %s %s, “%s,” %s.%s %s' % (raw('<span class="pubid">[C%d]</span>' % num), fmt_authors(c['authors']),
                                       jesc(c['title']), ', '.join(bits), note, doi_link(c['doi']))


def book_line(b, num):
    ident = doi_link(b['doi']) if b['doi'] else ('ISBN %s.' % b['isbn'])
    return '- %s %s, “%s,” in /%s/, %s, %d. %s' % (raw('<span class="pubid">[B%d]</span>' % num), fmt_authors(b['authors']),
                                                jesc(b['title']), jesc(b['booktitle']), jesc(b['publisher']),
                                                b['year'], ident)


def plain_line(s, prefix, num):
    s = jesc(s).replace('B. M. Lee', raw('<span class="me">B. M. Lee</span>'))
    return '- %s %s' % (raw('<span class="pubid">[%s%d]</span>' % (prefix, num)), s)


def rawblock(html):
    return '~~~\n{}{raw}\n%s\n~~~\n' % html


def write(name, text):
    # Included snippets start with a comment line: jemdoc's #include swallows the first line.
    if name.startswith('_'):
        text = '# generated by tools/build.py from tools/pubs_data.py; do not edit by hand\n' + text
    with open(os.path.join(SRC, name), 'w', encoding='utf-8') as f:
        f.write(text)


def main():
    J, B, C = P.journals(), P.books(), P.confs()
    nJ = len(J)
    num = {id(j): nJ - i for i, j in enumerate(J)}
    by_doi = {j['doi']: j for j in J}

    # selected publications (home page)
    sel = [j for j in J if 'sel' in j['flags']]
    write('_selected.jemdoc', '\n'.join(journal_line(j, num[id(j)]) for j in sel) + '\n')

    # representative publications per thrust (research page)
    for key, dois in REPRESENTATIVE.items():
        lines = [short_line(by_doi[d], num[id(by_doi[d])]) for d in dois]
        write('_rep_%s.jemdoc' % key, '\n'.join(lines) + '\n')

    # full publication page
    years = sorted({j['year'] for j in J}, reverse=True)
    sc = D.SCHOLAR
    au = P.authorship(J)
    out = ['# jemdoc: menu{MENU}{publications.html}, nofooter',
           '# jemdoc: title{Publications | Byung Moo Lee}',
           '= Publications', '',
           '%d journal articles {{&middot;}} %d book chapters {{&middot;}} %d international conference papers '
           '{{&middot;}} %d domestic conference papers {{&middot;}} [/patents.html %d patents and %d standard contributions]'
           % (nJ, len(B), len(C), len(P.plain(D.DOMESTIC)),
              len(P.plain(D.PATENTS_US)) + len(P.plain(D.PATENTS_US_APP)) + len(P.plain(D.PATENTS_KR)),
              len(P.plain(D.STANDARDS))), '',
           'Google Scholar ({{%s}}): %s citations, h-index %d, i10-index %d '
           '\\[[%s profile]\\]. An asterisk (\\*) marks the corresponding author. \\n\n'
           % (sc['asof'], sc.get('citations_text') or '{:,}'.format(sc['citations']), sc['h'], sc['i10'], sc['url'])
           + 'Journal articles by authorship: sole author {s} {{{{&middot;}}}} first author {f} {{{{&middot;}}}} corresponding author {r} {{{{&middot;}}}} co-author {o}. Each article is counted once; the first-author count includes {fc} articles on which he is also the corresponding author.'.format(
               s=au['sole'], f=au['first'], r=au['corr'], o=au['co'], fc=au['firstcorr']), '',
           rawblock('<p class="pub-toc">Jump to: <a href="#journals">Journal articles</a> &middot; '
                    '<a href="#books">Book chapters</a> &middot; <a href="#conferences">Conference papers</a> &middot; '
                    '<a href="#thesis">Dissertation</a> &middot; ' +
                    ' '.join('<a href="#y%d">%d</a>' % (y, y) for y in years) + '</p>'),
           rawblock('<h2 id="journals">Journal articles</h2>\n<div class="pubs">')]
    for y in years:
        out.append(rawblock('<h3 id="y%d">%d</h3>' % (y, y)))
        out += [journal_line(j, num[id(j)]) for j in J if j['year'] == y]
        out.append('')
    out.append(rawblock('</div>\n<h2 id="books">Book chapters</h2>\n<div class="pubs">'))
    out += [book_line(b, len(B) - i) for i, b in enumerate(B)]
    out.append('')
    out.append(rawblock('</div>\n<h2 id="conferences">International conference papers</h2>\n<div class="pubs">'))
    out += [conf_line(c, len(C) - i) for i, c in enumerate(C)]
    out.append('')
    out.append(rawblock('</div>\n<h2>Domestic conference papers</h2>\n<div class="pubs">'))
    dom = P.plain(D.DOMESTIC)
    out += [plain_line(s, 'D', len(dom) - i) for i, s in enumerate(dom)]
    out.append('')
    t = D.THESIS
    out.append(rawblock('</div>\n<h2 id="thesis">Dissertation</h2>\n<div class="pubs">'))
    out.append('- %s %s, “%s,” %s, %d.' % (raw('<span class="pubid">[T1]</span>'),
                                          raw('<span class="me">B. M. Lee</span>'), jesc(t[1]), jesc(t[2]), t[3]))
    out.append('')
    out.append(rawblock('</div>'))
    write('publications.jemdoc', '\n'.join(out) + '\n')

    # patents & standards page
    us, usa, kr, st = (P.plain(D.PATENTS_US), P.plain(D.PATENTS_US_APP), P.plain(D.PATENTS_KR), P.plain(D.STANDARDS))
    out = ['# jemdoc: menu{MENU}{patents.html}, nofooter',
           '# jemdoc: title{Patents and Standards | Byung Moo Lee}',
           '= Patents and Standard Contributions', '',
           '%d granted U.S. patents, %d granted Korean patents, and %d U.S. and Korean patent applications, from industrial research '
           'at KT, SAIT, and Samsung Electronics and from Sejong University.' % (len(us), sum(1 for s in kr if re.search(r'KR 10-\d{7},', s)), len(usa) + len(kr) - sum(1 for s in kr if re.search(r'KR 10-\d{7},', s))), '',
           rawblock('<h2>U.S. patents (granted)</h2>\n<div class="pubs">')]
    out += [plain_line(s, 'P', len(us) - i) for i, s in enumerate(us)]
    out += ['', rawblock('</div>\n<h2>U.S. patent applications</h2>\n<div class="pubs">')]
    out += [plain_line(s, 'A', len(usa) - i) for i, s in enumerate(usa)]
    out += ['', rawblock('</div>\n<h2>Korean patents and applications</h2>\n<div class="pubs">')]
    out += [plain_line(s, 'K', len(kr) - i) for i, s in enumerate(kr)]
    out += ['', rawblock('</div>\n<h2>Selected standard contributions</h2>\n<div class="pubs">')]
    out += [plain_line(s, 'S', len(st) - i) for i, s in enumerate(st)]
    out += ['', rawblock('</div>')]
    write('patents.jemdoc', '\n'.join(out) + '\n')

    # run jemdoc
    cmd = [sys.executable, os.path.join(HERE, 'jemdoc'), '-c', 'ispl.conf', '-o', ROOT + os.sep] + \
          ['%s.jemdoc' % p for p in PAGES]
    subprocess.run(cmd, cwd=SRC, check=True)
    print('Built %d pages into %s' % (len(PAGES), ROOT))


if __name__ == '__main__':
    main()
