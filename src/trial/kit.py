# 試作版（会社のマニュアル形式）の共通部品
import html
e = html.escape

CSS = r'''
:root{--ink:#1a1f2b;--sub:#555d6b;--line:#cfd5de;--soft:#f3f5f8;--navy:#14284b;--accent:#1d5ea8;--warn:#b42318;--warnbg:#fdf0ee;--ok:#0f7a5a;--okbg:#ecf7f2;--tip:#8a5a00;--tipbg:#fff6e0;--ap:#1d5ea8;--cl:#0f7a5a;--dl:#b45309;--mg:#7c3aed}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:#e9ecf1;color:var(--ink);font:400 16px/1.9 "Noto Sans JP",sans-serif;-webkit-text-size-adjust:100%}
a{color:var(--accent)}
.bar{position:sticky;top:0;z-index:5;background:var(--navy);color:#fff;display:flex;align-items:center;gap:14px;padding:10px 20px;font-size:13px}
.bar a{color:#fff;text-decoration:none;font-weight:700}
.bar .sp{flex:1;opacity:.75;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.bar .trial{background:#ffd24d;color:#3a2a00;border-radius:4px;padding:2px 8px;font-weight:700;white-space:nowrap}
.sheet{max-width:900px;margin:24px auto;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.08),0 8px 24px rgba(20,40,75,.06);padding:56px 68px}
h1,h2,h3{font-family:"Noto Serif JP",serif;color:var(--navy);line-height:1.45}
.kick{font-size:13px;letter-spacing:.15em;color:var(--sub);margin:0}
.ph{font-size:30px;margin:4px 0 18px;padding-bottom:14px;border-bottom:3px double var(--navy)}
h2{font-size:21px;margin:44px 0 14px;padding:6px 0 6px 14px;border-left:6px solid var(--navy);background:linear-gradient(90deg,var(--soft),#fff 70%)}
h3{font-size:17.5px;margin:26px 0 10px}
p{margin:0 0 12px}
ul,ol{margin:0 0 14px;padding-left:1.3em}
li{margin:3px 0}
.learn{border:1.5px solid var(--navy);border-radius:8px;padding:14px 20px;margin:0 0 8px}
.learn b{display:block;font-size:13px;letter-spacing:.1em;color:var(--navy)}
.learn ul{margin:6px 0 0}
.who{display:inline-block;font-size:12px;font-weight:700;border-radius:4px;padding:1px 8px;color:#fff;white-space:nowrap;vertical-align:1px}
.who.ap{background:var(--ap)}.who.cl{background:var(--cl)}.who.dl{background:var(--dl)}.who.mg{background:var(--mg)}
.meta{font-size:13.5px;color:var(--sub);margin:0 0 18px}
/* 箱 */
.box{border:1px solid var(--line);border-radius:8px;padding:14px 18px;margin:12px 0 18px;background:var(--soft)}
.box>b:first-child{display:block;margin-bottom:4px}
.box.warn{background:var(--warnbg);border-color:#f2c2bb}.box.warn>b:first-child{color:var(--warn)}
.box.ok{background:var(--okbg);border-color:#bfe3d2}.box.ok>b:first-child{color:var(--ok)}
.box.tip{background:var(--tipbg);border-color:#f0dca8}.box.tip>b:first-child{color:var(--tip)}
.box.why{background:#eef4fb;border-color:#c9dbf0}.box.why>b:first-child{color:var(--accent)}
.box ul{margin:0}
.key{background:var(--navy);color:#fff;border-radius:8px;padding:16px 22px;margin:28px 0 8px}
.key b{display:block;font-size:13px;letter-spacing:.12em;color:#ffd24d;margin-bottom:4px}
.key ul{margin:0}
/* 表 */
table.t{border-collapse:collapse;width:100%;font-size:15px;margin:6px 0 18px}
table.t th,table.t td{border:1px solid var(--line);padding:9px 12px;vertical-align:top;text-align:left}
table.t thead th{background:var(--navy);color:#fff;font-weight:500;font-size:14px}
table.t tbody th{background:var(--soft);font-weight:700}
table.t td.c{text-align:center}
.tw{overflow-x:auto}
/* 手順（番号つき） */
ol.st{list-style:none;padding:0;margin:8px 0 18px;counter-reset:s}
ol.st>li{counter-increment:s;position:relative;padding:12px 0 12px 52px;border-bottom:1px dashed var(--line);margin:0}
ol.st>li::before{content:counter(s);position:absolute;left:0;top:12px;width:36px;height:36px;border-radius:50%;background:var(--navy);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:16px}
ol.st>li>b:first-child{display:block;font-size:16.5px}
ol.st>li:last-child{border-bottom:0}
/* 画面の写真 */
figure.fg{margin:12px 0 18px}
figure.fg img{display:block;max-width:100%;border:1px solid var(--line);border-radius:6px}
figure.fg figcaption{font-size:13px;color:var(--sub);margin-top:6px}
figure.fg figcaption::before{content:"画面　";font-weight:700;color:var(--navy)}
/* 図解（共通の枠） */
figure.dg{margin:14px 0 22px;border:1px solid var(--line);border-radius:10px;padding:18px 18px 14px;background:#fbfcfe}
figure.dg>figcaption{font-size:13.5px;font-weight:700;color:var(--navy);margin-bottom:12px}
figure.dg>figcaption::before{content:"図解　";color:var(--accent)}
/* 日ごとの流れ */
.days{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.day{border:1.5px solid var(--navy);border-radius:8px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.day .dh{background:var(--navy);color:#fff;font-weight:700;padding:6px 12px;font-size:14px}
.day .db{padding:10px 12px;flex:1}
.day .db>b{display:block;font-size:17px}
.day .db span{font-size:13.5px;color:var(--sub)}
.day .df{display:grid;grid-template-columns:1fr 1fr;font-size:12.5px;font-weight:700}
.day .df .y{background:var(--okbg);color:var(--ok);padding:6px 8px}
.day .df .n{background:var(--warnbg);color:var(--warn);padding:6px 8px}
/* 横に並ぶ流れ */
.chain{display:flex;flex-wrap:wrap;align-items:stretch;gap:0;margin:4px 0}
.chain>div{flex:1 1 120px;min-width:110px;background:#fff;border:1.5px solid var(--navy);border-radius:8px;padding:10px 12px;font-size:14px;position:relative;margin:0 22px 10px 0}
.chain>div>b{display:block;font-size:15px;color:var(--navy)}
.chain>div::after{content:"";position:absolute;right:-18px;top:50%;width:10px;height:10px;border-top:3px solid var(--accent);border-right:3px solid var(--accent);transform:translateY(-50%) rotate(45deg)}
.chain>div:last-child{margin-right:0}.chain>div:last-child::after{display:none}
.chain>div.g{border-color:var(--ok);background:var(--okbg)}
.chain>div.r{border-color:var(--warn);background:var(--warnbg)}
/* カード */
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:6px 0 16px}
.card{border:1px solid var(--line);border-top:5px solid var(--c,var(--navy));border-radius:8px;padding:12px 14px;background:#fff}
.card .ic{height:40px;margin-bottom:6px}
.card .ic svg{height:40px;width:auto}
.card>b{display:block;font-size:15.5px;color:var(--navy)}
.card .v{font-size:20px;font-weight:700;color:var(--ink);display:block;margin:2px 0}
.card span{font-size:13.5px;color:var(--sub)}
/* 計算 */
.calc{border:2px solid var(--navy);border-radius:10px;overflow:hidden;margin:10px 0 18px}
.calc .ch{background:var(--navy);color:#fff;padding:8px 16px;font-weight:700;font-size:15px}
.calc .cr{display:grid;grid-template-columns:minmax(0,1fr) auto;border-top:1px solid var(--line);padding:9px 16px;align-items:baseline;gap:10px}
.calc .cr:first-of-type{border-top:0}
.calc .cr .n{font-weight:700;font-variant-numeric:tabular-nums;white-space:nowrap}
.calc .cr.tot{background:var(--tipbg);font-weight:700}
.calc .cr.tot .n{font-size:20px;color:var(--navy)}
.calc .cn{font-size:13px;color:var(--sub);padding:8px 16px;background:var(--soft);border-top:1px solid var(--line)}
/* 数直線（中央値） */
.scale{position:relative;height:96px;margin:10px 14px 8px}
.scale .ln{position:absolute;left:0;right:0;top:46px;height:4px;background:var(--line);border-radius:2px}
.scale .pt{position:absolute;top:30px;transform:translateX(-50%);text-align:center;font-size:12.5px;white-space:nowrap}
.scale .pt i{display:block;width:16px;height:16px;border-radius:50%;background:#fff;border:3px solid var(--sub);margin:8px auto 6px}
.scale .pt.mn i,.scale .pt.mx i{border-color:var(--navy)}
.scale .pt.pick i{background:var(--ok);border-color:var(--ok)}
.scale .pt.pick{color:var(--ok);font-weight:700}
.scale .mid{position:absolute;top:0;transform:translateX(-50%);font-size:12px;color:var(--warn);font-weight:700;text-align:center;white-space:nowrap}
.scale .mid::after{content:"";display:block;width:2px;height:40px;background:var(--warn);margin:2px auto 0}
/* 分かれ道 */
.tree{display:flex;flex-direction:column;gap:10px}
.q{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:10px;align-items:stretch}
.q .qq{background:#fff;border:1.5px solid var(--navy);border-radius:8px;padding:10px 14px;font-weight:700}
.q .qq small{display:block;font-weight:400;color:var(--sub);font-size:12.5px}
.q .aa{background:var(--okbg);border:1.5px solid var(--ok);border-radius:8px;padding:10px 14px;color:var(--ok);font-weight:700;position:relative}
.q .aa::before{content:"はい →";position:absolute;left:-2px;top:-11px;background:#fbfcfe;padding:0 4px;font-size:11px;color:var(--ok)}
.q .aa.r{background:var(--warnbg);border-color:var(--warn);color:var(--warn)}
/* チェックリスト */
ul.chk{list-style:none;padding:0;columns:2;column-gap:28px}
ul.chk li{break-inside:avoid;padding:6px 0 6px 30px;position:relative;border-bottom:1px dotted var(--line)}
ul.chk li::before{content:"";position:absolute;left:2px;top:10px;width:16px;height:16px;border:2px solid var(--navy);border-radius:3px;background:#fff}
/* 状態の帯 */
.status{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.status div{border-radius:8px;padding:10px 12px;font-size:13.5px;background:#fff;border:1.5px solid var(--line)}
.status div>b{display:block;font-size:14.5px}
.status .g{border-color:var(--ok);background:var(--okbg)}.status .g>b{color:var(--ok)}
.status .r{border-color:var(--warn);background:var(--warnbg)}.status .r>b{color:var(--warn)}
/* 帯グラフ（スコア） */
.bands{display:flex;border-radius:8px;overflow:hidden;font-size:13.5px;margin:6px 0}
.bands div{padding:10px 12px;color:#fff}
.bands div>b{display:block;font-size:15px}
/* 時計（時間） */
.clock{display:grid;grid-template-columns:8em minmax(0,1fr);gap:6px 10px;align-items:center;font-size:13.5px}
.clock .bar2{position:relative;height:26px;background:var(--soft);border-radius:4px}
.clock .bar2 span{position:absolute;top:0;bottom:0;border-radius:4px;color:#fff;font-size:12px;padding:3px 8px;white-space:nowrap;overflow:hidden}
.clock .ax{display:flex;justify-content:space-between;font-size:11.5px;color:var(--sub);grid-column:2}
/* 例文 */
.say{border-left:4px solid var(--accent);background:#f5f9fe;padding:10px 16px;margin:8px 0 16px;border-radius:0 8px 8px 0}
.say small{display:block;font-size:12px;color:var(--accent);font-weight:700}
pre.tmpl{white-space:pre-wrap;font:15px/1.8 "Noto Sans JP",sans-serif;background:#fff;border:1.5px dashed var(--line);border-radius:6px;padding:14px 18px;margin:6px 0 16px}
/* NG */
.ng{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:8px 0 16px}
.ng div{border:1.5px solid var(--warn);border-radius:8px;padding:12px 14px;background:#fff}
.ng div>b{display:block;color:var(--warn)}
.ng div>b::before{content:"✕ "}
.ng div span{font-size:13.5px;color:var(--sub)}
/* ページ送り・目次 */
.pager{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:40px}
.pager a{display:block;border:1px solid var(--line);border-radius:8px;padding:12px 16px;text-decoration:none;color:var(--ink);background:var(--soft)}
.pager a small{display:block;font-size:12px;color:var(--sub)}
.pager a b{color:var(--navy)}
.pager a.nx{text-align:right}
.pager a:hover{border-color:var(--navy)}
.items{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.items a{display:flex;gap:14px;align-items:flex-start;border:1px solid var(--line);border-radius:10px;padding:14px 16px;text-decoration:none;color:var(--ink);background:#fff;height:100%}
.items a:hover{border-color:var(--navy);box-shadow:0 2px 10px rgba(20,40,75,.08)}
.items .no{flex:none;width:34px;height:34px;border-radius:50%;background:var(--navy);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.items b{display:block;color:var(--navy);font-size:16px}
.items span{font-size:13.5px;color:var(--sub);line-height:1.6;display:block}
.grp{font-size:13px;font-weight:700;color:var(--sub);letter-spacing:.1em;margin:22px 0 8px}
.src{font-size:12.5px;color:var(--sub);border-top:1px solid var(--line);margin-top:32px;padding-top:10px}
.ill{display:flex;gap:14px;align-items:center;margin:6px 0 14px}
.ill svg{flex:none;width:72px;height:72px}
@media (max-width:760px){
 body{font-size:15.5px}
 .sheet{margin:0;padding:26px 18px;box-shadow:none}
 .ph{font-size:24px}
 h2{font-size:18.5px}
 .days,.status{grid-template-columns:minmax(0,1fr)}
 .q{grid-template-columns:minmax(0,1fr)}
 .q .aa{margin-left:18px}
 ul.chk{columns:1}
 .items{grid-template-columns:minmax(0,1fr)}
 .pager{grid-template-columns:minmax(0,1fr)}
 .chain{flex-direction:column}
 .chain>div{margin:0 0 22px 0;flex:none}
 table.t tbody th{min-width:6.5em}
 .chain>div::after{right:auto;left:50%;top:auto;bottom:-17px;transform:translateX(-50%) rotate(135deg)}
 .clock{grid-template-columns:6em minmax(0,1fr)}
 table.t{font-size:14px}
}
@media print{
 body{background:#fff;font-size:10.5pt}
 .bar,.pager{display:none}
 .sheet{box-shadow:none;margin:0;padding:0;max-width:none}
 h2,h3{break-after:avoid}
 figure,.box,.calc,table.t tr,.q{break-inside:avoid}
 @page{size:A4;margin:15mm}
}
'''

# 簡単な絵（オリジナルの線画）
ICON = {
 'person': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><circle cx="24" cy="15" r="8"/><path d="M8 42c2-9 9-14 16-14s14 5 16 14"/></svg>',
 'doc': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><path d="M12 5h17l9 9v29H12z"/><path d="M29 5v9h9M17 22h15M17 29h15M17 36h10"/></svg>',
 'card': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><rect x="5" y="11" width="38" height="26" rx="3"/><circle cx="16" cy="23" r="4"/><path d="M10 32c1-3 3-5 6-5s5 2 6 5M27 19h11M27 25h11M27 31h7"/></svg>',
 'car': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><path d="M6 30v-6l5-10h26l5 10v6z"/><path d="M11 24h26"/><circle cx="14" cy="32" r="4"/><circle cx="34" cy="32" r="4"/></svg>',
 'yen': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><circle cx="24" cy="24" r="18"/><path d="M16 13l8 11 8-11M24 24v12M17 25h14M17 31h14"/></svg>',
 'clock': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><circle cx="24" cy="24" r="18"/><path d="M24 13v11l8 5"/></svg>',
 'phone': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><rect x="14" y="5" width="20" height="38" rx="3"/><path d="M21 37h6"/></svg>',
 'mail': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><rect x="5" y="11" width="38" height="26" rx="3"/><path d="M6 13l18 13 18-13"/></svg>',
 'check': '<svg viewBox="0 0 48 48" fill="none" stroke="#0f7a5a" stroke-width="3"><circle cx="24" cy="24" r="18"/><path d="M15 24l6 6 12-13"/></svg>',
 'stop': '<svg viewBox="0 0 48 48" fill="none" stroke="#b42318" stroke-width="3"><circle cx="24" cy="24" r="18"/><path d="M12 12l24 24"/></svg>',
 'search': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><circle cx="21" cy="21" r="12"/><path d="M30 30l11 11"/></svg>',
 'pc': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><rect x="6" y="8" width="36" height="24" rx="2"/><path d="M18 40h12M24 32v8"/></svg>',
 'hand': '<svg viewBox="0 0 48 48" fill="none" stroke="#14284b" stroke-width="2.5"><path d="M6 28h10l8-4h10a3 3 0 010 6H24"/><path d="M16 36l8 2 16-8a3 3 0 00-3-5"/><path d="M6 24v14"/></svg>',
}

def icon(k):
    return f'<span class="ic">{ICON[k]}</span>'

def fig(src, cap):
    return (f'<figure class="fg"><a href="../../img/{src}" target="_blank" rel="noopener">'
            f'<img src="../../img/{src}" alt="{e(cap)}" loading="lazy"></a><figcaption>{e(cap)}</figcaption></figure>')

HEAD = '''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>{title}｜業務マニュアル（試作版）</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Noto+Serif+JP:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{css}">
</head><body>
<header class="bar"><a href="{home}">表紙・目次</a><a href="{chap}">{chapname}</a><span class="sp">{title}</span><span class="trial">試作版</span></header>
'''
