#!/usr/bin/env python3
# 画面つき手順書（m/*.html）を作る。使い方: python3 proc.py <repo>
import html, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps_premier import STEPS_PREMIER
from steps_more import STEPS_USS, STEPS_RL
from steps_ict import STEPS_ICT
from steps_kintone import STEPS_KI
OUT = sys.argv[1]
e = html.escape

DOCS = [
 dict(slug='kintone', imgdir='ki', steps=STEPS_KI, title='kintone・Lステップの初期対応', ch='2章 初期対応〜情報取得', full='s2-3',
      lead='問い合わせが来てから、電話して情報を取り、kintoneに結果を残すまでの流れです。どの媒体でも共通のやり方です。',
      sum=[('使う場面', '問い合わせが割り振られたとき'), ('目標', '通電はリードの80%、情報取得は通電の80%'), ('用意するもの', 'kintone、Lステップ、電話')],
      nxt=['情報がそろったら仮審査へ（<a href="premier.html">プレミアの手順書</a>）',
           '媒体ごとの受付のちがい（モビローン・MIC・クルマ王など）は全文マニュアル2章の<a href="../manual.html#s2-4">「媒体別の受付」</a>を見る',
           '審査をしたら、審査履歴（審査担当・車種・年式・走行距離・金額・日付・信販会社・結果）も入れる'],
      basis='全文マニュアル2章と、営業マニュアル第2版の画面', src=''),
 dict(slug='premier', ch='3章 審査〜可決', full='s3-4', imgdir='pm', steps=STEPS_PREMIER, title='プレミアの仮審査を申し込む',
      lead='最初にかける信販会社です。画面の順番どおりに12のSTEPで進みます。右の画面の赤枠と①②の番号が、左の説明の番号と対応しています。',
      sum=[('使う場面', '情報取得のあと、最初の仮審査'), ('結果が出る時期', '「審査中」なら翌日12時以降'), ('用意するもの', 'お客様の免許証の情報、車の情報（業販価格）')],
      nxt=['収入証明がある方は、USSの仮審査も同時に申し込む（<a href="uss.html">USSの手順書</a>）',
           '翌日に結果を確認する。どちらかが可決なら報告して終了（<a href="../manual.html#s3-7">「回答までの時間と作業時間」</a>）',
           '両方否決ならリローンへ進む（<a href="reloan.html">リローンの手順書</a>）'],
      src='金額の入れ方は、12/1に統一したやり方（業販価格×1.1＋115万円−26万円、13.9%、72回）にしています。'),
 dict(slug='uss', ch='3章 審査〜可決', full='s3-4', imgdir='uss', steps=STEPS_USS, title='USSの仮審査を申し込む',
      lead='収入証明がある方は、プレミアと同時にかけます。15時までに申し込めば当日に回答が出ます。右の画面の赤枠と①②の番号が、左の説明の番号と対応しています。',
      sum=[('使う場面', 'プレミアと同時（収入証明がある方だけ）'), ('結果が出る時期', '15時までの申込なら当日'), ('用意するもの', '免許証の表・裏、収入証明（給与明細・確定申告書）、車の情報')],
      nxt=['結果は当日（15時以降の申込は翌日）。可決・減額可決・否決をUSSシートに書き足す',
           'プレミアとUSSが両方否決ならリローンへ（<a href="reloan.html">リローンの手順書</a>）',
           'USSの条件：20歳以上・完済時65歳未満、年金のみは不可、国産車のみ'],
      src='源泉徴収票は、USSの収入証明には使えません。'),
 dict(slug='reloan', ch='3章 審査〜可決', full='s3-4', imgdir='rl', steps=STEPS_RL, title='リローンの仮審査を申し込む',
      lead='プレミアとUSSが両方否決のときにかけます。Excelの申込シートを作り、メールで送る方式です。右の画像の①②の番号が、左の説明の番号と対応しています。',
      sum=[('使う場面', 'プレミア・USSが両方否決のとき'), ('結果が出る時期', '当日（時間は不規則、日祝は休み）'), ('用意するもの', '免許証の表・裏の画像、お客様の情報、車の情報（販売価格・型式など）')],
      nxt=['回答は当日だが時間は不規則。日祝は休み',
           '否決ならICT（ノレル）へ（<a href="ict.html">ICTの手順書</a>）',
           'リローンの条件：18歳以上65歳未満、年金のみ不可、外国籍は永住権が必要、自動車関係の仕事はNG'],
      src='リース期間6年・希望回数72回・メール本文あり・CCありは、12/1に統一したやり方です。'),
 dict(slug='ict', ch='3章 審査〜可決', full='s3-8', imgdir='ict', steps=STEPS_ICT, title='ICT（ノレル）の審査と見積',
      lead='リローンまで否決になった方の最後の受け皿です。前半（STEP1〜5）が仮審査、後半（STEP6〜12）が可決後の見積づくりです。',
      sum=[('使う場面', 'リローンも否決のとき'), ('結果が出る時期', 'ICTの電話ヒアリング（11〜19時）のあと'), ('用意するもの', 'お客様の免許証の情報、勤務先・年収など。見積ではAIS評価書か出品表、見積書')],
      nxt=['可決（見積作成可能）したら、可決報告テンプレートでクローザーへ報告する（<a href="../manual.html#s3-9">「可決の定義・報告・引継ぎ」</a>）',
           '契約後：申込金（リース料2か月分）を契約書発行から14日以内に振込。初回引き落としは登録日の翌々月5日',
           '契約書・引落口座の登録・申込金の3点がそろったら納車手続きへ（<a href="../manual.html#s3-8">「ICTの詳細」</a>）'],
      basis='ICT社のオペレーションフロー資料と、全文マニュアル3章',
      src='ICTの内容は木村マネージャーから最新版をもらって差し替える予定です。'),
]

def fig(d, nums, caps):
    return ''.join(f'<figure><a href="../img/{d}/{n}.jpg" target="_blank" rel="noopener"><img src="../img/{d}/{n}.jpg" alt="{e(c)}" loading="lazy"></a><figcaption>{e(c)}</figcaption></figure>' for n, c in zip(nums, caps))

def step(d, i, s):
    body = ''
    if s.get('do'):
        body += '<ul class="do">' + ''.join(f'<li>{e(x)}</li>' for x in s['do']) + '</ul>'
    if s.get('fields'):
        body += '<dl class="fields">' + ''.join(f'<div><dt>{"<span class=\"mk\">" + m + "</span>" if m else ""}{e(n)}</dt><dd>{e(v)}</dd></div>' for m, n, v in s['fields']) + '</dl>'
    if s.get('after'):
        body += f'<p class="after">{e(s["after"])}</p>'
    if s.get('result'):
        body += '<table class="res"><thead><tr><th>表示</th><th>次にやること</th></tr></thead><tbody>' + ''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in s['result']) + '</tbody></table>'
    for kind, txt in s.get('note', []):
        lab = '注意' if kind == 'warn' else 'ポイント'
        body += f'<p class="note {kind}"><b>{lab}</b>{e(txt)}</p>'
    pic = f'<div class="pic">{fig(d, s["img"], s["cap"])}</div>' if s['img'] else ''
    cls = 'step' if s['img'] else 'step nopic'
    return f'<section class="{cls}" id="step{i}"><div class="txt"><p class="sn">STEP {i}</p><h2>{e(s["t"])}</h2>{body}</div>{pic}</section>'

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'proc.css'), encoding='utf-8').read()
others = lambda slug: ''.join(f'<a href="{x["slug"]}.html"{" aria-current=\"page\"" if x["slug"] == slug else ""}>{e(x["title"].replace("を申し込む", "").replace("の審査と見積", "").replace("・Lステップの初期対応", "初期対応"))}</a>' for x in DOCS)

os.makedirs(f'{OUT}/m', exist_ok=True)
for D in DOCS:
    toc = ''.join(f'<li><a href="#step{i}"><span>{i}</span>{e(s["t"])}</a></li>' for i, s in enumerate(D['steps'], 1))
    steps = ''.join(step(D['imgdir'], i, s) for i, s in enumerate(D['steps'], 1))
    sm = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in D['sum'])
    nx = ''.join(f'<li>{x}</li>' for x in D['nxt'])
    page = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>{e(D["title"])}｜手順書</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Zen+Kaku+Gothic+New:wght@700;900&display=swap" rel="stylesheet">
<style>{CSS}</style></head>
<body>
<header class="bar"><a href="../index.html">ホーム</a><span>{e(D["ch"])} ／ 手順書</span><a href="../manual.html#{D["full"]}">全文で見る</a></header>
<div class="cover"><div class="in">
 <p class="k">{e(D["ch"])} ／ 手順書</p>
 <h1>{e(D["title"])}</h1>
 <p class="l">{e(D["lead"])}</p>
 <nav class="sib" aria-label="ほかの手順書">{others(D["slug"])}</nav>
</div></div>
<main><div class="in">
 <div class="sum">{sm}</div>
 <nav class="toc" aria-label="手順の目次"><h2>手順</h2><ol>{toc}</ol></nav>
 {steps}
 <section class="next"><h2>終わったら</h2><ul>{nx}</ul></section>
 <p class="src">元にした資料：{e(D.get('basis', '審査マニュアル《プレミア、USS、リローン》'))}。画面は資料から切り出したものです。お客様の名前・電話番号、担当者の電話番号・免許証番号などは黒塗りしています。ログインID・パスワードは載せていません。{e(D["src"])}</p>
</div></main>
</body></html>'''
    open(f'{OUT}/m/{D["slug"]}.html', 'w', encoding='utf-8').write(page)
    print(D['slug'], len(D['steps']))
