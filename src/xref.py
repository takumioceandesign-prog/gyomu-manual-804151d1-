# 本文中の「（3-5）」のような番号の参照を、通常表示では節の名前で見せる
import re
from bs4 import BeautifulSoup, NavigableString

def titles_from(master_soup):
    t = {}
    for h in master_soup.select('section.sec[id] > h3'):
        sp = h.find_all('span')
        if len(sp) >= 2:
            t[h.parent['id'][1:]] = sp[1].get_text(strip=True)
    return t

REF = re.compile(r'(?<![\d.])(\d{1,2}-\d{1,2})((?:-\d{1,2})*)(?![\d])')

def link(num_full, sec, titles, href_prefix):
    title = titles.get(sec)
    if not title:
        return None
    if list(titles.values()).count(title) > 1:
        title = f'{sec.split("-")[0]}章の「{title}」'
    else:
        title = f'「{title}」'
    return (f'<a class="xref" href="{href_prefix}#s{sec}"><span class="rn">{num_full}</span>'
            f'<span class="rt">{title}</span></a>')

def convert(root, titles, href_prefix='', skip=('a', 'script', 'style', 'h3', 'h2', 'figcaption', 'nav')):
    n = 0
    for t in list(root.find_all(string=REF)):
        if not isinstance(t, NavigableString) or t.find_parent(skip):
            continue
        s = str(t); out = []; last = 0; changed = False
        for m in REF.finditer(s):
            sec = m.group(1); full = m.group(0)
            l = link(full, sec, titles, href_prefix)
            if not l:
                continue
            out.append(_esc(s[last:m.start()])); out.append(l); last = m.end(); changed = True; n += 1
        if changed:
            out.append(_esc(s[last:]))
            t.replace_with(BeautifulSoup(''.join(out), 'html.parser'))
    return n

def _esc(x):
    return x.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
