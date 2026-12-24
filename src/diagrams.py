# 全文マニュアルの各章の最初に入れる図解（内容は原本の各節に合わせる）
def steps(title, items, note=''):
    lis = ''.join(f'<li><b>{a}</b>{f"<span>{b}</span>" if b else ""}</li>' for a, b in items)
    return f'<figure class="dg"><figcaption>図解：{title}</figcaption><ol class="dsteps">{lis}</ol>{f"<p class=dnote>{note}</p>" if note else ""}</figure>'

FUNNEL = '''<figure class="dg"><figcaption>図解：問い合わせから成約までの段階と目標（1-7）</figcaption>
<ol class="funnel">
<li style="--w:100%"><b>リード</b><span>問い合わせが来た</span></li>
<li style="--w:88%"><b>通電</b><span>LINEの返信が来た、または電話がつながった</span><em>リードの80%</em></li>
<li style="--w:76%"><b>情報取得</b><span>運転免許証の番号を取得できた</span><em>通電の80%</em></li>
<li style="--w:66%"><b>審査</b><span>審査を流した（結果は問わない）</span></li>
<li style="--w:56%"><b>可決</b><span>審査に通った。アポが取れなければここで止まる</span></li>
<li style="--w:48%"><b>商談</b><span>商談のアポが取れた</span></li>
<li style="--w:40%"><b>成約</b><span>契約が決まった</span><em>情報取得の40%</em></li>
</ol></figure>'''

REVIEW = '''<figure class="dg"><figcaption>図解：審査の順番（3-1）。可決が出たら、次の会社にはかけずにすぐクローザーへ報告する</figcaption>
<div class="tree">
<div class="node n1"><p class="day">1日目</p><b>プレミア</b><span>収入証明がある方は、USSも同時にかける</span></div>
<div class="arrow">翌日に結果を確認</div>
<div class="fork"><div class="yes">どちらかが可決 → 報告して終了</div><div class="no">両方否決 ↓</div></div>
<div class="node n2"><p class="day">2日目</p><b>リローン</b><span>重複チェックをしてから申し込む</span></div>
<div class="arrow">翌日に結果を確認</div>
<div class="fork"><div class="yes">可決 → 報告して終了</div><div class="no">否決 ↓</div></div>
<div class="node n3"><p class="day">3日目</p><b>ICT（ノレル）へ送客</b><span>CICに載らないので信用回復にはならない</span></div>
</div>
<p class="dnote">画面つきの手順書：<a href="m/premier.html">プレミア</a>／<a href="m/uss.html">USS</a>／<a href="m/reloan.html">リローン</a>／<a href="m/ict.html">ICT（ノレル）</a></p></figure>'''

CLAIM = '''<figure class="dg"><figcaption>図解：納車後に「不具合がある」と連絡が来たとき（11-3〜11-5）</figcaption>
<ol class="dsteps">
<li><b>聞き取る</b><span>いつから・どんな症状か・警告灯・写真や動画をLINEで</span></li>
<li><b>安全を確認</b><span>走れない・警告灯 → 運転をやめてもらう</span></li>
<li><b>その場で答えない</b><span>「上長と確認して折り返します」</span></li>
<li><b>すぐ上長へ報告</b><span>その日のうちではなく、受けたらすぐ</span></li>
<li><b>上長と切り分ける</b><span>下の4つのどれか</span></li>
<li><b>上長が折り返す</b><span>折り返しの電話は上長以上</span></li>
</ol>
<div class="cats"><div><b>取付忘れ</b><span>付いているはずの物がない</span></div><div><b>故障</b><span>機械として壊れている</span></div><div><b>お客様の感覚</b><span>壊れてはいないが気になる</span></div><div><b>クレーム</b><span>対応や説明への不満</span></div></div>
<p class="dnote warn">絶対のルール：新人はお客様に何も約束しない。必ず上長に相談する</p></figure>'''

DIAG = {
 'c1': FUNNEL,
 'c2': steps('初期対応の流れ（2-1・2-2）。ゴールは、審査に出せる状態を最短で作ること', [
    ('連絡する', 'その源泉の名乗りを使う'), ('審査不安を聞く', '4W1H1Rで'), ('情報取得', '運転免許証の番号など、審査に必要な最低限の情報'),
    ('kintoneに入力', '入力ルールのとおり'), ('審査へ', '3章の順番で')],
    '画面つきの手順書：<a href="m/kintone.html">kintone・Lステップの初期対応</a>'),
 'c3': REVIEW,
 'c4': steps('商談の流れ（4-4〜4-14）。1回目の商談で「あなたから買う」と言ってもらう', [
    ('可決', ''), ('30分以内に電話', 'つながらなければSMSとLINE'), ('日程を決める', 'LINEで3候補'),
    ('初回商談', '関係づくり・信用回復の話・ヒアリング'), ('車選び', '予算 → 月額 → 車の上限'), ('金額と粗利', ''),
    ('クロージング', '本審査'), ('契約の説明', '信販会社ごとの違いは別紙')],
    '<a href="mindset.html">営業の心構え</a>を先に読む。初回商談で2割が決まる'),
 'c5': steps('仕入れの流れ（5章）', [
    ('車を探す', '車の情報はオークネットが基準'), ('2人でチェック', '車両落札時のチェックリスト'),
    ('申込み・落札', 'ネクステージ業販・オークション'), ('LINEで共有', '業販は宮内マネージャーに'),
    ('到着日にクレーム申請', '不具合はすぐ上長へ')]),
 'c6-1': steps('成約から納車チームへの引継ぎ（6-1）', [
    ('本申込を完了', '契約書をダウンロードできる状態に'), ('ご案内LINEを追加', 'LINEの名前を「お客様名/信販会社/担当名」に'),
    ('引継ぎ書を渡す', '成約の翌日までにChatworkで'), ('整備依頼', '整備依頼書とスプレッドシート')]),
 'c7': steps('契約まわりの流れ（7-2〜7-7）', [
    ('引継ぎ', 'LINEを書類タブへ、管理表に入力'), ('書類を発送', '原則翌日、レターパック'),
    ('写真で確認', '返送前に記入漏れ・押印漏れを確認'), ('原本の到着・確認', ''),
    ('契約の進み具合', '信販会社ごとに放置しない'), ('登録・車庫証明', '行政書士に依頼')]),
 'c8': steps('マネーチャート（8-2〜8-5）', [
    ('フェーズ1 成約時', '業販登録・成約報告・注文書'), ('フェーズ2 納車後', '納車報告・確定粗利'), ('フェーズ3 立替精算後', '着金報告・業販の注文書と請求書')]),
 'c9': steps('納車までの流れ（9章）', [
    ('入庫チェック', '整備工場が行う'), ('整備', ''), ('鈑金', ''), ('仕上げ', ''),
    ('登録', '予備検査渡し、書類と車庫証明は行政書士へ'), ('納車チェック', '納車チェックシート'), ('陸送', '営業マンか納車チームが依頼')]),
 'c10': steps('入金の流れ（10-1）', [
    ('車検証ができあがる', ''), ('その日に立替を依頼', '立替はすべて車検証の後'), ('着金', 'プレミアは3営業日後。保険証券で加入が確認できないと着金しない')]),
 'c11': CLAIM,
}
