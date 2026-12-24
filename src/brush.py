#!/usr/bin/env python3
"""運用版の全文マニュアル（manual.html）を、原本（src/master.html）から作る。
原本は今までどおりの「組み立て版」。ここでは表示を整え、
通常表示（新人・現場向け）と管理者表示（会議・編集向け）を切り替えられるようにする。
使い方: python3 brush.py <repo>
"""
import re, sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagrams import DIAG
from xref import titles_from, convert
from bs4 import BeautifulSoup, NavigableString

REPO = sys.argv[1]
SRC = f'{REPO}/src/master.html'
OUT = f'{REPO}/manual.html'
UPDATED = '2026年12月24日'

ADMIN_SEC = re.compile(r'未決事項|他の章から入れる候補|確認の進め方')
ROLES = [
    ('アポインター', '問い合わせから可決まで', [('1', '問い合わせ'), ('2', '初期対応'), ('3', '審査')]),
    ('クローザー', '商談から成約・仕入れまで', [('4', '商談'), ('5', '仕入れ'), ('11', 'クレーム対応')]),
    ('納車チーム', '成約後の書類・整備・登録・納車', [('6-1', '車両の実務'), ('6-2', '判断'), ('7', '契約'), ('9', '納車'), ('10', '入金'), ('11', 'クレーム対応')]),
    ('管理者', '全章と会社としての処理', [('8', '会社の処理'), ('11', 'クレーム対応')]),
]

soup = BeautifulSoup(open(SRC, encoding='utf-8').read(), 'html.parser')

# ---- 題名・ブランド ----
soup.title.string = '業務マニュアル（全文）｜低与信 業務マニュアル'
brand = soup.select_one('.brand')
brand.clear()
a = soup.new_tag('a', href='index.html'); a['class'] = 'home'; a.string = '低与信 業務マニュアル'
brand.append(a)
sm = soup.new_tag('small'); sm.string = f'全文・{UPDATED}更新'
brand.append(sm)

# ---- 表示の切り替えボタン ----
tb = soup.select_one('.topbar-in')
tools = BeautifulSoup('<div class="vtools"><a class="vhome" href="index.html">ホーム</a>'
                      '<button type="button" id="modebtn" aria-pressed="false">管理者表示</button></div>', 'html.parser')
tb.select_one('.search').insert_after(tools)

# ---- 管理者だけに見せるもの ----
def mark(el):
    cls = el.get('class', [])
    if 'adm' not in cls:
        el['class'] = cls + ['adm']

for p in soup.select('p.status'):
    mark(p)
# owner内の要確認などの括弧書きは管理者表示へ
for p in soup.select('p.owner'):
    s = str(p)
    s2 = re.sub(r'\s*(\[要確認[^\]]*\])', r' <span class="adm">\1</span>', s)
    if s2 != s:
        p.replace_with(BeautifulSoup(s2, 'html.parser'))
for sec in soup.select('section.sec'):
    title = sec.h3.get_text(' ', strip=True)
    if ADMIN_SEC.search(title) or 'pend' in sec.get('class', []):
        mark(sec)
        # 章の節ナビのリンクも
        for na in soup.select(f'a[href="#{sec["id"]}"]'):
            mark(na)
        continue
    # 依頼の付いた項目は、その下の項目も含めて管理者表示へ
    items = sec.select('li.it')
    def lvl(li):
        c = li.get('class', [])
        return 3 if 'l3' in c else 2 if 'l2' in c else 1
    hide_until = None
    for li in items:
        lv = lvl(li)
        if hide_until is not None:
            if lv > hide_until:
                mark(li); continue
            hide_until = None
        if li.select_one('.tx > .tag.t-ir, .tx .tag.t-ir'):
            mark(li); hide_until = lv
    if items and all('adm' in li.get('class', []) for li in items):
        mark(sec)
for t in soup.select('.tag.t-mi'):
    mark(t)
for t in soup.select('.tag.t-an'):
    t['data-run'] = '暫定'; t['data-adm'] = t.get_text()
for t in soup.select('.tag.t-kk'):
    t['data-run'] = '確認中'; t['data-adm'] = t.get_text()

# ---- 8章は管理者向け ----
c8 = soup.select_one('#c8 .chead')
if c8:
    note = BeautifulSoup('<p class="forwho">管理者向けの章です。社長・宮内マネージャー・岸原店長が理解しておく内容で、新人研修では詳しく扱いません。</p>', 'html.parser')
    c8.select_one('h2').insert_after(note)
r8 = soup.select_one('.rail a[href="#c8"] .ct')
if r8:
    r8.append(BeautifulSoup('<em class="rtag">管理者</em>', 'html.parser'))

# ---- 章ごとの図解 ----
for cid, snippet in DIAG.items():
    hd = soup.select_one(f'#{cid} > header.chead')
    if hd:
        hd.insert_after(BeautifulSoup(snippet, 'html.parser'))

# 番号の参照を節の名前に（通常表示）
TITLES = titles_from(soup)
print('xref', sum(convert(x, TITLES) for x in soup.select('.it > .tx')))
# 図解の見出しの（3-1）などは管理者表示だけ
for fc in soup.select('figure.dg > figcaption'):
    s_ = str(fc)
    s2 = re.sub(r'（[0-9０-９\-〜・、章 ]*\d-\d[0-9\-〜・、章 ]*）', lambda m: f'<span class="adm">{m.group(0)}</span>', s_)
    if s2 != s_: fc.replace_with(BeautifulSoup(s2, 'html.parser'))
# 章の頭の節リスト（チップ）の番号を包む
for a in soup.select('.chead a'):
    s_ = a.get_text()
    m = re.match(r'^(\d+-\d+)\s*(.*)$', s_)
    if m:
        a.clear(); a.append(BeautifulSoup(f'<span class="cn">{m.group(1)} </span>{m.group(2)}', 'html.parser'))

# 責任者の行は管理者表示だけ
for p_ in soup.select('p.owner'):
    p_['class'] = p_.get('class', []) + ['adm']

# ---- 節の頭に画面つき手順書へのリンク ----
MLINK = {'s2-2': [('kintone', 'kintone・Lステップの初期対応')], 's2-3': [('kintone', 'kintone・Lステップの初期対応')],
         's3-4': [('premier', 'プレミア'), ('uss', 'USS'), ('reloan', 'リローン'), ('ict', 'ICT（ノレル）')],
         's3-8': [('ict', 'ICT（ノレル）の審査と見積')]}
for sid, links in MLINK.items():
    h = soup.select_one(f'#{sid} > h3')
    if h:
        a = '／'.join(f'<a href="m/{s}.html">{n}</a>' for s, n in links)
        h.insert_after(BeautifulSoup(f'<p class="mlink"><b>画面つき手順書</b>{a}</p>', 'html.parser'))

# ---- はじめの説明を作り直す ----
intro = soup.select_one('section.intro')
roles_html = ''.join(
    f'<div class="role"><p class="rn">{n}</p><p class="rd">{d}</p><p class="rc">' +
    ''.join(f'<a href="#c{c}"><b>{c}</b>{t}</a>' for c, t in chs) + '</p></div>'
    for n, d, chs in ROLES)
intro_new = BeautifulSoup(f'''<section class="intro">
  <p class="kick">全文</p>
  <h1>問い合わせから入金、納車後のクレーム対応まで</h1>
  <p class="lead">全11章を1ページにまとめています。上の検索窓で言葉を入れると、その言葉がある項目だけが残ります。役割ごとに、まず読む章はここです。</p>
  <div class="roles">{roles_html}</div>
  <div class="howto">
    <p class="run-only"><b>通常表示</b>　決まったルールだけを表示しています。<span class="tag t-an">暫定</span>は正式決定前の内容、<span class="tag t-kk">確認中</span>は担当者に確認している内容です。<span class="tag t-wt">渡部社長</span>は渡部社長のトーク・ポイントです。</p>
    <p class="adm-only"><b>管理者表示</b>　会議で直すための表示です。項目番号、各章の状態、未決事項、追記の依頼（<span class="tag t-ir">依頼</span>）、原稿の出どころ（<span class="tag t-mi">宮内</span>）も表示しています。</p>
  </div>
  <p class="links"><a href="checklist.html">研修の目次兼チェックリスト</a><a href="mindset.html">営業の心構え</a><a href="shinpan.html">別紙：信販会社ごとの契約の違い</a></p>
</section>''', 'html.parser')
intro.replace_with(intro_new)

# ---- 追加のCSS・JS ----
css = open(os.path.dirname(os.path.abspath(__file__)) + '/manual_add.css', encoding='utf-8').read()
st = soup.new_tag('style'); st['id'] = 'brush'; st.string = css
soup.head.append(st)
js = open(os.path.dirname(os.path.abspath(__file__)) + '/manual_add.js', encoding='utf-8').read()
sc = soup.new_tag('script'); sc.string = js
soup.body.append(sc)
soup.body['class'] = soup.body.get('class', []) + ['run']

out = str(soup)
open(OUT, 'w', encoding='utf-8').write(out)
n_adm = out.count(' adm"') + out.count(' adm ')
print('manual.html', len(out), 'adm marks', len(soup.select('.adm')))
