#!/usr/bin/env python3
# 試作版（会社のマニュアル形式）を作る。使い方: python3 build.py <repo>
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import CSS, HEAD, e
import ch3

REPO = sys.argv[1]
OUT = f'{REPO}/trial'
os.makedirs(f'{OUT}/ch3', exist_ok=True)
open(f'{OUT}/manual.css', 'w', encoding='utf-8').write(CSS)

CHAPS = [(1, '問い合わせ（送客）'), (2, '初期対応〜情報取得'), (3, '審査〜可決'), (4, '商談'), (5, '仕入れ'),
         (6, '成約後（車両の実務・判断）'), (7, '成約後の契約など'), (8, '会社としての処理（管理者向け）'),
         (9, '納車'), (10, '入金'), (11, '納車後のクレーム対応')]
READY = {3: 'ch3/index.html'}

def head(title, depth):
    up = '../' * depth
    return HEAD.format(title=e(title), css=f'{up}manual.css', home=f'{up}index.html',
                       chap=('index.html' if depth else 'ch3/index.html'), chapname='第3章')

# ---- 章の目次ページ ----
C = ch3.CH; pages = ch3.P
grp_html = ''; cur = None; items = ''
for i, p in enumerate(pages, 1):
    if p['grp'] != cur:
        if cur is not None:
            grp_html += f'<p class="grp">{e(cur)}</p><ul class="items">{items}</ul>'
        cur = p['grp']; items = ''
    items += f'<li><a href="{p["slug"]}.html"><span class="no">{i}</span><div><b>{e(p["title"])}</b><span>{e(p["sub"])}</span></div></a></li>'
grp_html += f'<p class="grp">{e(cur)}</p><ul class="items">{items}</ul>'

idx = head(C['name'], 1) + f'''<main class="sheet">
<p class="kick">第{C["no"]}章</p><h1 class="ph">{e(C["short"])}</h1>
<p>{e(C["lead"])}</p>
<p class="meta">この章を使う人：<span class="who ap">アポインター</span>（審査担当）　引継ぎ先：<span class="who cl">クローザー</span>（{e(C["after"])}）</p>
<figure class="dg"><figcaption>この章の流れ</figcaption>
<div class="chain"><div><b>準備</b>書類・仮車両・金額</div><div><b>申込</b>プレミア（＋USS）→ リローン → ICT</div><div><b>結果</b>翌日に確認・kintoneへ</div><div class="g"><b>引継ぎ</b>可決報告 → クローザー</div></div>
</figure>
<h2>項目</h2>
<p>知りたい項目を押すと、そのページに飛びます。はじめての人は1から順に読んでください。</p>
{grp_html}
<p class="src">この章は、全文マニュアルの3章「審査〜可決」をもとに、説明・図解・計算の例を足して作っています。決まりの中身は全文と同じです。会議用の「未決事項」は入れていません。</p>
</main></body></html>'''
open(f'{OUT}/ch3/index.html', 'w', encoding='utf-8').write(idx)

# ---- 各項目のページ ----
for i, p in enumerate(pages):
    prv = pages[i - 1] if i > 0 else None
    nxt = pages[i + 1] if i + 1 < len(pages) else None
    pg = '<nav class="pager">'
    pg += (f'<a href="{prv["slug"]}.html"><small>← 前の項目</small><b>{e(prv["title"])}</b></a>' if prv
           else '<a href="index.html"><small>← 章の目次</small><b>第3章 審査〜可決</b></a>')
    pg += (f'<a class="nx" href="{nxt["slug"]}.html"><small>次の項目 →</small><b>{e(nxt["title"])}</b></a>' if nxt
           else '<a class="nx" href="index.html"><small>章の目次へ →</small><b>第3章 審査〜可決</b></a>')
    pg += '</nav>'
    learn = ''.join(f'<li>{e(x)}</li>' for x in p['learn'])
    key = ''.join(f'<li>{e(x)}</li>' for x in p['key'])
    html = head(p['title'], 1) + f'''<main class="sheet">
<p class="kick">第3章　審査〜可決　／　項目 {i + 1}</p>
<h1 class="ph">{e(p["title"])}</h1>
<div class="learn"><b>このページでわかること</b><ul>{learn}</ul></div>
{p["body"]}
<div class="key"><b>ここだけは覚える</b><ul>{key}</ul></div>
{pg}
</main></body></html>'''
    open(f'{OUT}/ch3/{p["slug"]}.html', 'w', encoding='utf-8').write(html)

# ---- 表紙・はじめに・目次（trial/index.html） ----
toc = ''.join(
    f'<li><span class="no">第{n}章</span><span class="tt">' + (f'<a href="{READY[n]}">{e(t)}</a>' if n in READY else e(t)) +
    f'</span><span class="st{" ok" if n in READY else ""}">{"試作で作成" if n in READY else "これから"}</span></li>'
    for n, t in CHAPS)
front = head('表紙・目次', 0).replace('<a href="ch3/index.html">第3章</a>', '') + f'''
<section class="sheet cover-s">
 <p class="kick">低与信 自動車販売</p>
 <h1 class="ph" style="font-size:40px;border:0;margin:90px 0 4px">業務マニュアル</h1>
 <p style="font-size:19px;color:var(--sub)">問い合わせから納車後の対応まで</p>
 <p style="border-left:4px solid var(--navy);padding-left:14px;color:var(--sub);margin:28px 0 70px">お客様からの問い合わせを受けてから、審査・商談・成約・書類・納車・入金・クレーム対応までの仕事の進め方と、守るルールをまとめたものです。</p>
 <table class="t" style="max-width:520px"><tbody>
  <tr><th>版</th><td>試作版（形式の確認用）</td></tr>
  <tr><th>作成日</th><td>2026年12月25日</td></tr>
  <tr><th>対象者</th><td>アポインター、クローザー、納車チーム、上長</td></tr>
  <tr><th>取り扱い</th><td>社外秘。共有は社内のLINEグループだけ</td></tr>
 </tbody></table>
</section>
<section class="sheet">
 <p class="kick">はじめに</p><h1 class="ph">このマニュアルについて</h1>
 <h2>目的</h2>
 <p>だれが担当しても、同じ手順・同じ品質で仕事を進められるようにするためのマニュアルです。新人の研修と、日々の仕事で迷ったときの確認に使います。</p>
 <h2>使い方</h2>
 <ul>
  <li>章ごとに、最初のページ（章の目次）に項目の一覧があります。知りたい項目を押すと、そのページに飛びます。</li>
  <li>各ページは「このページでわかること」から始まり、図解・手順・例のあと、最後に「ここだけは覚える」でまとめています。</li>
  <li>ページの下の「前の項目」「次の項目」で、順番に読み進められます。</li>
  <li>画面の操作は、ページの中の「画面つき手順書」を開いて確認します。</li>
  <li>ログインID・パスワードは、このマニュアルには載せていません。部署で管理している記入欄を見てください。</li>
 </ul>
 <h2>基本のルール</h2>
 <div class="box ok"><b>大切にする3つのこと</b><ul><li>次の工程を止めない</li><li>確認を後回しにしない</li><li>お客様を待たせない</li></ul></div>
 <div class="box"><b>迷ったとき</b>自己判断せず、上長に相談する。</div>
 <h2>仕事の全体の流れと担当</h2>
 <figure class="dg"><figcaption>問い合わせから入金まで</figcaption>
 <div class="chain">
  <div style="border-color:var(--ap)"><b>問い合わせ</b><span class="who ap">アポインター</span></div>
  <div style="border-color:var(--ap)"><b>初期対応・情報取得</b><span class="who ap">アポインター</span></div>
  <div style="border-color:var(--ap);background:#eef4fb"><b><a href="ch3/index.html">審査〜可決</a></b><span class="who ap">アポインター</span></div>
  <div style="border-color:var(--cl)"><b>商談</b><span class="who cl">クローザー</span></div>
  <div style="border-color:var(--cl)"><b>仕入れ</b><span class="who cl">クローザー</span></div>
 </div>
 <div class="chain">
  <div style="border-color:var(--dl)"><b>成約後の実務</b><span class="who dl">納車チーム</span></div>
  <div style="border-color:var(--dl)"><b>契約・書類</b><span class="who dl">納車チーム</span></div>
  <div style="border-color:var(--dl)"><b>納車</b><span class="who dl">納車チーム</span></div>
  <div style="border-color:var(--mg)"><b>入金</b><span class="who mg">上長</span></div>
 </div>
 <p style="font-size:13px;color:var(--sub);margin:4px 0 0">納車後のクレーム対応は、全員が関わります。</p>
 </figure>
 <h2>全員で使う言葉</h2>
 <div class="tw"><table class="t"><tbody>
  <tr><th>通電</th><td>お客様からLINEの返信が来た、または電話がつながったとき</td></tr>
  <tr><th>情報取得</th><td>運転免許証の番号を取得できたとき</td></tr>
  <tr><th>審査</th><td>審査を流したとき（結果は問わない）</td></tr>
  <tr><th>可決</th><td>審査に通ったとき。商談のアポが取れなければ「可決」のまま</td></tr>
  <tr><th>商談</th><td>商談のアポが取れたとき</td></tr>
 </tbody></table></div>
 <h2>目次</h2>
 <ol class="toc">{toc}</ol>
</section>
</body></html>'''
front = front.replace('</head>', '<style>.toc{list-style:none;margin:0;padding:0}.toc li{display:flex;align-items:baseline;gap:10px;padding:10px 0;border-bottom:1px dotted var(--line)}.toc .no{width:4.5em;color:var(--sub);font-size:14px;flex:none}.toc .tt{flex:1}.toc .st{font-size:12px;color:var(--sub);white-space:nowrap}.toc .st.ok{color:var(--ok);font-weight:700}.cover-s{border-top:14px solid var(--navy)}</style></head>')
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(front)
print('pages', len(pages) + 2)
