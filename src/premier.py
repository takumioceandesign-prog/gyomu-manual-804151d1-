#!/usr/bin/env python3
# 手順書サンプル：プレミアの仮審査（m/premier.html）
import html, sys
OUT = sys.argv[1]
e = html.escape

STEPS = [
 dict(t='「新規クレジット申込」を開く', img=['01', '02'],
      cap=['ショートカットメニューの「クレジット」を押す', 'WEB手続きの「新規クレジット申込」を押す'],
      do=['ログイン後のショートカットメニューで「クレジット」を押す', '「WEB手続き」の中の「新規クレジット申込」を押す'],
      note=[('info', 'ログインID・パスワードはマニュアルには載せていません。部署で管理している記入欄を見てください')]),
 dict(t='基本情報を入れる', img=['03'], cap=['基本情報の画面。①〜⑤の5か所を入れる'],
      fields=[('①', 'お客様名', '例：山田　太郎。姓と名の間に全角スペースを入れる'),
              ('②', '販売担当者名', '自分の名前。姓と名の間に全角スペース'),
              ('③', '申込区分', '「個人申込」を選ぶ'),
              ('④', '販売形態', '「店舗」を選ぶ'),
              ('⑤', '分割払方法', '「通常分割払」を選ぶ')]),
 dict(t='試算条件を入れて「試算」を押す', img=['04'], cap=['試算条件の画面。画像の金額（9.9%・84回・諸費用30万円）は以前の例で、今は下の値を入れる'],
      fields=[('①', '提携先', '「通常オート」を選ぶ'),
              ('②', 'ローン種別', '「中古車」を選ぶ'),
              ('③', '車両本体価格（税抜）', '業販価格×1.1＋115万円−26万円'),
              ('④', '諸費用', '18万円（付属品の欄には8万円）'),
              ('⑤', '実質年率', '13.9%'),
              ('⑥', 'お支払回数', '72回')],
      after='入れ終わったら「試算」を押し、試算の内容を確かめてから「次へ」を押す',
      note=[('warn', '提携先・ローン種別は、1つ選ぶたびに画面が更新される。1つずつ選ぶ')]),
 dict(t='車の情報を入れる', img=['05'], cap=['車両情報の画面。※の付いた項目だけ入れる'],
      do=['※の付いた項目だけ入れる（メーカー・車種名・年式・色・排気量・走行距離）',
          '走行距離は繰り上げる（例：2.3万km → 3万km）',
          '主な使用目的は「通勤・通学」',
          '登録は「自家用」（事業用は扱えない）',
          '「次へ」→ 受付内容を確かめて「次へ」']),
 dict(t='画像の添付は「なし」で進む', img=['06'], cap=['画像データアップロードの画面。仮審査では画像なしで進める'],
      do=['仮審査では画像の添付はなしでよい',
          '下の「携帯・スマホから添付、または添付なしの場合」を押す'],
      note=[('info', '外国籍の方は、免許証と在留カードの表裏を添付する')]),
 dict(t='申込方法を選ぶ', img=['07', '08'], cap=['申込方法の確認の画面', '「次へ」を押すと出る確認。「OK」を押す'],
      do=['「店頭にてお申込を継続される場合」を選ぶ', '「次へ」を押すと上に確認が出るので「OK」を押す']),
 dict(t='申込内容を確かめて同意する', img=['09'], cap=['申込内容の確認と同意の画面'],
      do=['基本情報・車両情報・クレジット契約情報に間違いがないか確かめる',
          '下までスクロールして、2つの同意にチェックする（個人情報の取扱い／クレジット契約約款）',
          '「上記内容を同意のうえ、販売店さまに代理入力を依頼」にチェックする',
          '「オートクレジット＆カード同時申込」は「不要」を選ぶ',
          '「同意して進む」を押す'],
      note=[('warn', '同時申込を「申し込む」にすると、お客様にメールが届いてしまう。必ず「不要」')]),
 dict(t='お客様の情報を入れる（名前・生年月日・住所）', img=['10'], cap=['お客様情報の画面。※の付いた項目はすべて必須'],
      fields=[('①', '名前', '免許証の漢字と同じにする（髙・高、﨑・崎など）。カナは14文字、漢字は7文字まで'),
              ('②', '生年月日', '免許証と同じか確かめる'),
              ('③', '現住所', '「住所検索」を押して郵便番号で探す。出てこなければ郵便番号をネットで確かめ、県名と住所の途中まで入れて検索')],
      note=[('info', '外国籍の方は、姓名に関係なく入るところまで左詰めで入れる（入りきらなくてよい）。漢字の欄には英語の表記を入れる'),
            ('info', '名前・生年月日・住所・免許証番号は、免許証かマイナンバーカードに合わせればよい')]),
 dict(t='居住年数とお仕事を入れる', img=['11'], cap=['お客様情報の続き'],
      fields=[('④', '居住年数', '1年単位なので、月は繰り上げる（例：0年3か月 → 1年）'),
              ('⑤', 'お仕事', 'プルダウンから雇用形態を選ぶ')],
      note=[('info', '自営業で屋号が株式会社・有限会社・合同会社などの方は「正社員」を選び、次の画面で役職を「役員」や「代表」にする'),
            ('info', '年金をもらいながら働いている方は、次の画面で勤務先を入れる。年金だけの方はそのまま進む')]),
 dict(t='勤務先を入れる', img=['12'], cap=['お勤め先情報の画面'],
      fields=[('⑥', '勤め先名', 'フリガナは長いと入らないので、入るところまで'),
              ('⑦', '勤め先電話番号', '携帯電話の番号のときは、ハイフンなしで入れる'),
              ('⑧', '役職', '役員などがあれば入れる。なければ空欄')],
      after='お客様の情報に間違いがないか確かめて「お申込みへ」を押す'),
 dict(t='「審査申込」を選ぶ', img=['13'], cap=['申込みの選択の画面'],
      do=['「審査申込」を選んで「次へ」'],
      note=[('warn', '「本申込」を選ばない。仮審査は必ず「審査申込」')]),
 dict(t='申込書を送って自動審査を待つ', img=['14'], cap=['申込書ダウンロードと送信の画面'],
      do=['「同意のうえ、申込書ダウンロードと審査申し込みを行う」を押す',
          '続けて「自動審査を行う」を押す',
          '結果が出るまで待つ。表示は「審査中」「お見送り」「自動可決」のどれか'],
      result=[('審査中', '翌日12時以降に、「プレミアオートクレジット」の審査回答に結果が出る（3-7）'),
              ('自動可決', '可決なので、そのまま共有する（自動可決はほとんどない）'),
              ('お見送り', '否決。単元7の順番どおり、次の信販会社（USS・リローン）に進む')]),
]

def fig(nums, caps):
    return ''.join(f'<figure><a href="../img/pm/{n}.jpg" target="_blank" rel="noopener"><img src="../img/pm/{n}.jpg" alt="{e(c)}" loading="lazy"></a><figcaption>{e(c)}</figcaption></figure>' for n, c in zip(nums, caps))

def step(i, s):
    body = ''
    if s.get('do'):
        body += '<ul class="do">' + ''.join(f'<li>{e(x)}</li>' for x in s['do']) + '</ul>'
    if s.get('fields'):
        body += '<dl class="fields">' + ''.join(f'<div><dt><span class="mk">{m}</span>{e(n)}</dt><dd>{e(v)}</dd></div>' for m, n, v in s['fields']) + '</dl>'
    if s.get('after'):
        body += f'<p class="after">{e(s["after"])}</p>'
    if s.get('result'):
        body += '<table class="res"><thead><tr><th>表示</th><th>次にやること</th></tr></thead><tbody>' + ''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in s['result']) + '</tbody></table>'
    for kind, txt in s.get('note', []):
        lab = '注意' if kind == 'warn' else 'ポイント'
        body += f'<p class="note {kind}"><b>{lab}</b>{e(txt)}</p>'
    return (f'<section class="step" id="step{i}"><div class="txt"><p class="sn">STEP {i}</p><h2>{e(s["t"])}</h2>{body}</div>'
            f'<div class="pic">{fig(s["img"], s["cap"])}</div></section>')

toc = ''.join(f'<li><a href="#step{i}"><span>{i}</span>{e(s["t"])}</a></li>' for i, s in enumerate(STEPS, 1))
steps = ''.join(step(i, s) for i, s in enumerate(STEPS, 1))

page = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>プレミアの仮審査｜手順書</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Zen+Kaku+Gothic+New:wght@700;900&display=swap" rel="stylesheet">
<style>
/*
VOICE: 画面の横に置いて、上から順に操作していく作業手順書。
IDEA: 家電やソフトの取扱説明書。左に手順、右にその画面。画面の①②と説明の①②が対応する。
PICTURE: 各STEPの画面写真。押す所・入れる所は元の赤枠のまま。
COLOUR and TYPE: 紺 #0f2747・青 #1d5ea8・白。注意は赤、ポイントは青。Zen Kaku Gothic New + Noto Sans JP。
LAYOUT: 表紙帯 → 概要（目的・時間・用意するもの）→ 手順の目次 → STEP 1〜12（左に説明、右に画面）→ 次にやること。
*/
:root{{color-scheme:light dark;--bg:light-dark(#f3f5f8,#0f131a);--surface:light-dark(#fff,#161c26);--ink:light-dark(#172030,#e5eaf1);--muted:light-dark(#5b6678,#9ba7b9);--line:light-dark(#dce2ea,#283244);--accent:light-dark(#1d5ea8,#82b2ef);--aw:light-dark(#e8eff9,#1a2840);--navy:light-dark(#0f2747,#0b1830);--red:light-dark(#b42318,#f2a3a3);--redb:light-dark(#fdecea,#3d1a1a);--yel:#ffd34d}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 "Noto Sans JP","Hiragino Sans","Yu Gothic",sans-serif;overflow-x:clip}}
a{{color:var(--accent)}}
.bar{{position:sticky;top:0;z-index:5;background:var(--navy);display:flex;gap:14px;align-items:center;padding:0 max(4vw,14px);min-height:50px;font-size:14px}}
.bar a{{color:#fff;text-decoration:none;font-weight:700;white-space:nowrap}}.bar span{{flex:1;color:#b9c7dc;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}
.cover{{background:var(--navy);color:#fff;padding:20px max(4vw,14px) 36px}}
.in{{max-width:1140px;margin:0 auto}}
.cover .k{{margin:0;color:#9fc0ec;font-weight:700;font-size:14px}}
h1{{margin:4px 0 8px;font:900 clamp(28px,5vw,44px)/1.15 "Zen Kaku Gothic New",sans-serif}}
.cover p.l{{margin:0;color:#c9d5e6;max-width:60ch}}
.sum{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:-18px}}
.sum div{{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px 16px;box-shadow:0 2px 10px rgba(15,39,71,.07)}}
.sum b{{display:block;font-size:13px;color:var(--muted)}}.sum span{{font-weight:700}}
main{{padding:0 max(4vw,14px) 60px}}
.toc{{margin:22px 0 8px;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px 18px}}
.toc h2{{margin:0 0 8px;font:700 16px "Zen Kaku Gothic New",sans-serif}}
.toc ol{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px 16px}}
.toc a{{display:flex;gap:8px;text-decoration:none;color:var(--ink);font-size:14px;padding:4px 0}}
.toc a span{{flex:none;display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:var(--aw);color:var(--accent);font-weight:700;font-size:12px}}
.step{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:24px;align-items:start;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:22px 24px;margin-top:18px;scroll-margin-top:64px}}
.sn{{margin:0;font-weight:900;color:var(--accent);font-size:14px;letter-spacing:.04em}}
.step h2{{margin:2px 0 12px;font:900 22px/1.35 "Zen Kaku Gothic New",sans-serif;text-wrap:pretty}}
ul.do{{margin:0 0 10px;padding:0;list-style:none;counter-reset:d}}
ul.do li{{counter-increment:d;position:relative;padding:6px 0 6px 34px;border-top:1px solid var(--line)}}
ul.do li:first-child{{border-top:0}}
ul.do li::before{{content:counter(d);position:absolute;left:0;top:7px;width:24px;height:24px;border-radius:6px;background:var(--navy);color:#fff;font-weight:700;font-size:13px;display:grid;place-items:center}}
dl.fields{{margin:0 0 10px;display:grid;gap:8px}}
dl.fields div{{display:grid;grid-template-columns:minmax(7em,auto) minmax(0,1fr);gap:4px 12px;background:var(--bg);border-radius:10px;padding:8px 12px}}
dt{{font-weight:700;display:flex;gap:6px;align-items:baseline}}dd{{margin:0}}
.mk{{color:var(--red);font-weight:900}}
.after{{margin:6px 0 10px;font-weight:700}}
.note{{margin:8px 0 0;padding:10px 14px;border-radius:10px;font-size:15px}}
.note b{{display:block;font-size:13px}}
.note.warn{{background:var(--redb);color:var(--red)}}
.note.info{{background:var(--aw)}}.note.info b{{color:var(--accent)}}
table.res{{width:100%;border-collapse:collapse;margin:6px 0 4px;font-size:15px}}
.res th,.res td{{border-top:1px solid var(--line);padding:8px;text-align:left;vertical-align:top}}
.res thead th{{border-top:0;font-size:13px;color:var(--muted)}}.res tbody th{{white-space:nowrap}}
.pic{{display:grid;gap:12px}}
figure{{margin:0}}
figure a{{display:block;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff}}
figure img{{display:block;width:100%;height:auto}}
figcaption{{font-size:13px;color:var(--muted);margin-top:4px}}
.next{{margin-top:22px;background:var(--navy);color:#fff;border-radius:16px;padding:20px 24px}}
.next h2{{margin:0 0 6px;font:900 20px "Zen Kaku Gothic New",sans-serif}}.next ul{{margin:0;padding-left:1.2em}}.next a{{color:#fff}}
.src{{font-size:13px;color:var(--muted);margin-top:16px}}
:focus-visible{{outline:3px solid var(--yel);outline-offset:2px}}
@media(max-width:860px){{.step{{grid-template-columns:minmax(0,1fr)}}.toc ol{{grid-template-columns:minmax(0,1fr)}}.sum{{grid-template-columns:minmax(0,1fr)}}}}
@media(max-width:520px){{dl.fields div{{grid-template-columns:minmax(0,1fr)}}.step{{padding:16px}}}}
@media print{{.bar,.toc{{display:none}}.cover{{background:none;color:#000}}.cover p.l,.cover .k{{color:#000}}.step{{break-inside:avoid;border:1px solid #999}}.next{{background:none;color:#000;border:1px solid #000}}.next a{{color:#000}}}}
</style></head>
<body>
<header class="bar"><a href="../index.html">ホーム</a><span>3章 審査〜可決 ／ 手順書</span><a href="../manual.html#s3-4">全文で見る</a></header>
<div class="cover"><div class="in">
 <p class="k">3章 審査〜可決 ／ 手順書</p>
 <h1>プレミアの仮審査を申し込む</h1>
 <p class="l">最初にかける信販会社です。画面の順番どおりに12のSTEPで進みます。右の画面の赤枠と①②の番号が、左の説明の番号と対応しています。</p>
</div></div>
<main><div class="in">
 <div class="sum">
  <div><b>使う場面</b><span>情報取得のあと、最初の仮審査</span></div>
  <div><b>かかる時間</b><span>目安10分</span></div>
  <div><b>用意するもの</b><span>お客様の免許証の情報、車の情報（業販価格）</span></div>
 </div>
 <nav class="toc" aria-label="手順の目次"><h2>手順</h2><ol>{toc}</ol></nav>
 {steps}
 <section class="next"><h2>終わったら</h2><ul>
  <li>収入証明がある方は、USSの仮審査も同時に申し込む（<a href="../d/9.html#uss">USSの手順</a>）</li>
  <li>翌日に結果を確認する。どちらかが可決なら報告して終了（<a href="../manual.html#s3-7">3-7</a>）</li>
  <li>両方否決ならリローンへ進む（<a href="../d/9.html#reloan">リローンの手順</a>）</li>
 </ul></section>
 <p class="src">元にした資料：審査マニュアル《プレミア、USS、リローン》。画面は資料から切り出したもので、入力例は架空です。金額の入れ方は、12/1に統一したやり方（業販価格×1.1＋115万円−26万円、13.9%、72回）にしています。</p>
</div></main>
</body></html>'''
import os
os.makedirs(f'{OUT}/m', exist_ok=True)
open(f'{OUT}/m/premier.html', 'w', encoding='utf-8').write(page)
print('ok')
