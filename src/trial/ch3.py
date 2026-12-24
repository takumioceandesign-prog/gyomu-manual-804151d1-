# 第3章 審査〜可決（試作版）の各ページ
from kit import fig, icon, ICON

CH = dict(no=3, name='第3章 審査〜可決', short='審査〜可決',
          lead='お客様の情報がそろったら、信販会社に審査をかけて「可決」をもらい、クローザーへ引き継ぎます。この章では、その全部の流れを1項目ずつ説明します。',
          who='アポインター（審査担当）', after='第4章 商談')

P = []

# ---------------------------------------------------------------- 1
P.append(dict(slug='01', grp='全体をつかむ', title='審査の全体像と順番',
 sub='どの会社に、どの順番で、何日かけて審査するか',
 learn=['審査をかける信販会社の順番', '1日目・2日目・3日目にやること', '可決が出たらすぐやること'],
 body=f'''
<h2>審査とは</h2>
<div class="ill">{ICON['doc']}<p>お客様が車をローンやリースで買えるかどうかを、信販会社に判断してもらうことです。うちのお客様は、過去にローンの支払いが遅れたなど、信用情報に不安がある方が多いので、<b>通りやすい会社から順番に</b>かけていきます。</p></div>
<p>審査に通ることを<b>「可決」</b>、通らないことを<b>「否決」</b>といいます。可決が出ないとクローザーは商談ができないので、審査はこの仕事のいちばん大事な関所です。</p>

<h2>審査の順番</h2>
<figure class="dg"><figcaption>可決が出るまで、3日で4社に進む</figcaption>
<div class="days">
 <div class="day"><div class="dh">1日目</div><div class="db"><b>プレミア</b><span>最初にかける。給与明細などの収入証明がある方は、<b>USSも同時に</b>かける</span></div><div class="df"><div class="y">どちらか可決 → 終了</div><div class="n">両方否決 → 2日目へ</div></div></div>
 <div class="day"><div class="dh">2日目</div><div class="db"><b>リローン</b><span>前日の結果を確認してから申し込む</span></div><div class="df"><div class="y">可決 → 終了</div><div class="n">否決 → 3日目へ</div></div></div>
 <div class="day"><div class="dh">3日目</div><div class="db"><b>ICT（ノレル）</b><span>最後の受け皿。CICに載らないので、信用回復にはならない</span></div><div class="df"><div class="y">可決 → 終了</div><div class="n">否決 → 上長に相談</div></div></div>
</div></figure>
<div class="box why"><b>なぜ1日ずつ進むのか</b>プレミア・USS・リローンは、結果の確認が<b>翌日</b>になることが多いからです。可決が出たら次の会社にはかけない決まりなので、前の会社の結果を見てから次へ進みます。<b>翌日に必ず結果を見て、否決なら次へ</b>、を守ります。</div>
<div class="box"><b>「否決 → 上長に相談」について</b>ICTまで否決になったときの扱いは、元のマニュアルに決まりがありません。迷ったら自己判断せず上長に相談する、という全体のルールに沿って書いています。</div>

<h2>可決が出たら</h2>
<div class="chain"><div class="g"><b>可決が出た</b>どの会社でも</div><div><b>次の会社にはかけない</b>審査はそこで終わり</div><div><b>すぐクローザーへ報告</b>可決報告テンプレートで</div></div>
<p>報告のしかたは<a href="12.html">「可決の数え方・報告・引継ぎ」</a>のページで説明します。</p>

<h2>可決を出す工夫</h2>
<p>希望の金額のまま出して否決で終わらせないことが大事です（渡部社長）。</p>
<figure class="dg"><figcaption>希望額で通らなさそうなときは、減額でも可決をもらう</figcaption>
<div class="chain"><div><b>お客様の希望</b>300万円のアルファード30</div><div><b>年収・勤続年数などを見る</b>希望額では厳しそう</div><div><b>お客様に確認</b>「減額でも承諾していいですか」</div><div class="g"><b>可決をもらう</b>180万円・200万円でも可決</div></div>
</figure>
<p>可決が出れば、クローザーがその金額の中で車を提案できます。<b>可決が出ないと営業できません。</b></p>
<div class="box warn"><b>注意</b>今まさに支払いが遅れている方は、どの会社も厳しくなります。</div>
''',
 key=['順番は プレミア（＋USS）→ リローン → ICT', '結果は翌日に必ず確認し、否決なら次へ', '可決が出たら次の会社にはかけず、すぐクローザーへ報告', '希望額で無理そうなら、減額でも可決をもらう']))

# ---------------------------------------------------------------- 2
P.append(dict(slug='02', grp='全体をつかむ', title='信販会社の選び方',
 sub='お客様の過去の事情を聞いて、合う会社を選ぶ',
 learn=['審査不安の聞き方（4W1H1R）', '会社ごとに向いているお客様', '聞いた話を審査に役立つ1文にまとめる方法'],
 body=f'''
<h2>まず「審査不安」を聞く</h2>
<p>信販会社は、会社ごとに「どんな過去なら通しやすいか」が違います。だから最初に、お客様の過去の事情（審査不安）を聞きます。聞き方は<b>4W1H1R</b>です。</p>
<figure class="dg"><figcaption>4W1H1R ＝ 6つのことを聞く</figcaption>
<div class="cards">
 <div class="card" style="--c:var(--accent)"><b>いつ</b><span>何年前の話か</span></div>
 <div class="card" style="--c:#94a3b8"><b>誰が</b><span>ご本人か、家族か</span></div>
 <div class="card" style="--c:#94a3b8"><b>何を</b><span>カード、携帯、ローンなど</span></div>
 <div class="card" style="--c:var(--accent)"><b>なぜ</b><span>そうなった理由</span></div>
 <div class="card" style="--c:var(--accent)"><b>どのように</b><span>滞納・債務整理・自己破産など</span></div>
 <div class="card" style="--c:var(--accent)"><b>結果どうなったか</b><span>今は払い終わったか、遅れていないか</span></div>
</div>
<p style="font-size:13.5px;margin:0">青い4つ（<b>いつ・なぜ・どのように・結果</b>）が分かれば、審査先を選べます。</p>
</figure>
<div class="box tip"><b>聞くときのコツ</b>「なんでそんなことを言わないといけないのか」となったら深追いしません。聞き方の全体は第2章にあります。</div>

<h2>会社ごとに向いているお客様</h2>
<div class="tw"><table class="t">
<thead><tr><th>信販会社</th><th>向いているお客様</th></tr></thead>
<tbody>
<tr><th>プレミア</th><td>過去に滞納があるが今は追いついている・完済している／任意整理から3年以上／個人再生・自己破産から5年以上／20歳未満で他社が通らなかった</td></tr>
<tr><th>USS</th><td>直近の信用情報は問題ないが過去に事故がある／任意整理から日が浅くても今は遅れがない</td></tr>
<tr><th>リローン</th><td>自己破産で免責が降りている／直近で傷がついたが復帰しようとしている（保証人条件が多い）。今まさに延滞中でなければほぼ審査できる。残債務額を見られている傾向がある</td></tr>
<tr><th>モデルクレジット</th><td>法的手続きを終えた／軽い延滞・過去の延滞がある（原則、九州・中国エリア）</td></tr>
<tr><th>ICT</th><td>通常の信販で難しい方。独自の「AI与信スコア」で審査する（基本は中古車）</td></tr>
</tbody></table></div>

<h2>表の読み方の例</h2>
<figure class="dg"><figcaption>聞いた話から、表の「向いているお客様」に当てはめる</figcaption>
<div class="tree">
 <div class="q"><div class="qq">今まさに支払いが遅れている<small>今月の支払いが止まっている など</small></div><div class="aa r">どの会社も厳しい</div></div>
 <div class="q"><div class="qq">任意整理から3年以上、または個人再生・自己破産から5年以上たっている</div><div class="aa">プレミアに向いている</div></div>
 <div class="q"><div class="qq">過去に事故はあるが、直近の信用情報は問題ない<small>任意整理から日が浅くても、今は遅れていない</small></div><div class="aa">USSに向いている（収入証明が必要）</div></div>
 <div class="q"><div class="qq">自己破産で免責が降りている／直近で傷がついたが復帰しようとしている</div><div class="aa">リローンに向いている（保証人条件が多い）</div></div>
 <div class="q"><div class="qq">上のどれも難しい</div><div class="aa">ICTを考える</div></div>
</div></figure>
<p>どの場合も、<b>かける順番は<a href="01.html">「審査の全体像と順番」</a>のとおり</b>です。表は「この方はどこで通りやすそうか」を見当つけるために使い、クローザーへの引継ぎや商談の準備にも生かします。</p>

<h2>聞いた話を1文にまとめる</h2>
<p>聞いた悪い話（ネガティブ）に、「しかし〜だから大丈夫」という良い話（ポジティブ）をつないで1文にします。リローンの申込シートの備考などに使います。</p>
<div class="say"><small>まとめ方の例</small>3年前、借入が年収を超えて自己破産。現在は借入なし。10年勤めており減給や降格がないため、収入は安定している。</div>
<p>ポジティブにできる話の例：</p>
<div class="cards">
 <div class="card" style="--c:var(--ok)"><b>勤続年数が長い</b></div>
 <div class="card" style="--c:var(--ok)"><b>年収・世帯年収が高い</b></div>
 <div class="card" style="--c:var(--ok)"><b>家賃の負担がない</b></div>
 <div class="card" style="--c:var(--ok)"><b>購入理由がはっきりしている</b></div>
 <div class="card" style="--c:var(--ok)"><b>家族・保証人の協力がある</b></div>
 <div class="card" style="--c:var(--ok)"><b>居住年数が長い</b></div>
</div>
''',
 key=['審査不安は「いつ・なぜ・どのように・結果」を必ず聞く', '会社ごとに通りやすい過去が違う。表で見当をつける', '悪い話＋良い話を1文にまとめて審査に生かす']))

# ---------------------------------------------------------------- 3
P.append(dict(slug='03', grp='審査の準備', title='書類と重複の確認',
 sub='申し込む前に、書類の不備とグループ内の重複をなくす',
 learn=['免許証・収入証明で見るところ', 'グループ内の重複チェックのやり方', 'よくある間違い'],
 body=f'''
<h2>なぜ最初に確認するのか</h2>
<p>名前の漢字1字や書類の不備で、審査は差し戻されます。また、グループ内の別の部署で同じお客様が審査済みのこともあります。<b>申し込む前に確認しておくと、やり直しが減ります。</b></p>

<h2>確認するもの</h2>
<div class="cards">
 <div class="card">{icon('card')}<b>運転免許証</b><span>全社で必要</span></div>
 <div class="card">{icon('doc')}<b>収入証明</b><span>USS・リローンで必要</span></div>
 <div class="card">{icon('card')}<b>在留カード</b><span>外国籍の方</span></div>
 <div class="card">{icon('search')}<b>重複チェック</b><span>USS・リローン</span></div>
</div>

<h3>運転免許証</h3>
<ul class="chk">
 <li>有効期限が切れていない</li>
 <li>リローンは、期限まで1か月を切っていたら更新してから審査する</li>
 <li>反射やピントのずれで読めない所がない</li>
 <li>外国籍の方は、在留カードの表裏も確認する</li>
 <li>名前の漢字を免許証と同じにする（髙・高、﨑・崎など）</li>
</ul>

<h3>収入証明（USS・リローン）</h3>
<div class="tw"><table class="t">
<thead><tr><th>書類</th><th>見るところ</th></tr></thead>
<tbody>
<tr><th>給与明細</th><td>会社名・本人の名前・支給年月日（前月分）が載っているか</td></tr>
<tr><th>確定申告書<br><small>（個人事業主）</small></th><td>前年分。受付日時の記載か、受信通知があるか</td></tr>
<tr><th>源泉徴収票</th><td><b style="color:var(--warn)">USSでは使えない</b></td></tr>
</tbody></table></div>

<h2>グループ内の重複チェック</h2>
<figure class="dg"><figcaption>会社ごとに見る場所が違う</figcaption>
<div class="cards">
 <div class="card" style="--c:var(--accent)"><b>USS</b><span>共有の「審査関連」スプレッドシートのUSSシートに、審査の前に入力する。<br>名前が<b style="color:var(--warn)">赤くなったら</b>、過去にグループ内で審査歴がある → 上長に確認</span></div>
 <div class="card" style="--c:var(--ok)"><b>リローン</b><span>重複チェックシステムにフルネーム（姓と名の間にスペースなし）を入れる。<br>赤くなり同一人物ならグループ内で審査済みのため不可。1か月以上たっていれば可。ただし直近の結果はほぼ変わらないので、過去の結果を先に見る</span></div>
</div></figure>
{fig('fig3-J.jpg', 'リローンの重複チェックシステム')}

<div class="box warn"><b>よくある間違い</b><ul>
<li>名前の漢字が免許証と違う（髙を高にしてしまう など）</li>
<li>給与明細が前月分ではない</li>
<li>USSに源泉徴収票を出してしまう</li>
</ul></div>
''',
 key=['免許証の期限・写り・漢字を確認', 'USS・リローンは収入証明（給与明細は前月分）', '申し込む前にグループ内の重複を確認']))

# ---------------------------------------------------------------- 4
P.append(dict(slug='04', grp='審査の準備', title='仮車両の選び方',
 sub='審査に使う「仮の車」をルールどおりに選ぶ',
 learn=['仮車両とは何か', '車種・年式・走行距離・価格の決め方', '「中央値」の選び方', 'ネクステージストック・アイオークでの探し方'],
 body=f'''
<h2>仮車両とは</h2>
<div class="ill">{ICON['car']}<p>審査は、実際に買う車ではなく<b>「仮の車両」</b>でかけます。実際に買う車は、可決のあとお客様と決めるからです。仮車両は迷わず、<b>ルールどおり淡々と</b>選びます。</p></div>

<h2>4つのルール</h2>
<div class="cards">
 <div class="card">{icon('car')}<b>車種</b><span class="v">希望車種</span><span>お客様の希望の車種</span></div>
 <div class="card">{icon('clock')}<b>年式</b><span class="v">7〜3年前</span><span>今年から数えて7年前〜3年前</span></div>
 <div class="card">{icon('search')}<b>走行距離</b><span class="v">3万〜7万km</span></div>
 <div class="card">{icon('yen')}<b>価格</b><span class="v">中央値</span><span>業販価格の真ん中</span></div>
</div>

<h2>「中央値」の選び方</h2>
<p>検索結果の<b>一番安い車と一番高い車の、ちょうど真ん中の金額</b>の車を選びます。</p>
<ul>
<li>同じ金額の車が複数あれば、上に表示されている車</li>
<li>ちょうどの金額の車がなければ、一番近い金額の<b>「高い方」</b></li>
</ul>
<figure class="dg"><figcaption>例：検索結果が5台（業販価格 89万・95万・102万・110万・128万円）のとき</figcaption>
<div class="scale">
 <div class="ln"></div>
 <div class="mid" style="left:50%">真ん中 108.5万円</div>
 <div class="pt mn" style="left:0%"><i></i>89万<br>一番安い</div>
 <div class="pt" style="left:15.4%"><i></i>95万</div>
 <div class="pt" style="left:33.3%"><i></i>102万</div>
 <div class="pt pick" style="left:53.8%"><i></i>110万<br>これを選ぶ</div>
 <div class="pt mx" style="left:100%"><i></i>128万<br>一番高い</div>
</div>
<p style="font-size:13.5px;margin:34px 0 0">（89万＋128万）÷2 ＝ 108.5万円。ちょうどの車がないので、近い金額の「高い方」の<b>110万円</b>の車を選ぶ。金額は説明のための例です。</p>
</figure>

<h2>探し方</h2>
<ol class="st">
<li><b>ネクステージストックで検索する</b>メーカー・車名・年式・走行距離を指定して検索します。{fig('fig3-A.jpg', 'ネクステージストックの「車両を検索」')}</li>
<li><b>中央値の車を選ぶ</b>検索結果の業販価格を見て、上の選び方で1台選びます。{fig('fig3-D.jpg', '検索結果。業販価格を見て、真ん中の金額の車を選ぶ')}</li>
<li><b>10台以下しか出なければ、アイオークで探し直す</b>
 <div class="chain" style="margin-top:8px"><div>「共有在庫＆一発落札」の「全選択」→ 次へ</div><div>車種名を選んで「条件を追加する」</div><div>年式・走行距離を入れて次へ</div><div>「スタート」列の▼で並び替え、最高・最安を見る</div><div class="g">中央値の車を選ぶ</div></div>
 {fig('fig3-B.jpg', 'アイオークでメーカーと車名を選び「条件を追加する」')}{fig('fig3-C.jpg', 'アイオークで年式・走行距離などの条件を入れる')}</li>
<li><b>選んだ車の情報を控える</b>車種・年式・走行距離・業販価格を控えます。<b>この業販価格が、プレミア・リローンの金額のもと</b>になります（<a href="05.html">審査の金額設定</a>）。</li>
</ol>

<div class="box"><b>こんなときは</b><ul>
<li>リローン・ICTに進むときは、その会社の車両条件に合う仮車両に替える（<a href="05.html">車両条件の表</a>）</li>
<li>希望車種がはっきりしないときは、総額100万〜200万円の推奨車両リストで審査をかけてよい</li>
</ul></div>
''',
 key=['仮車両はルールどおり。迷わない', '希望車種・7〜3年前・3万〜7万km・中央値', '中央値は「一番安い車と一番高い車の真ん中」。なければ近い「高い方」', '選んだ車の業販価格を控える']))

# ---------------------------------------------------------------- 5
P.append(dict(slug='05', grp='審査の準備', title='審査の金額設定と車両条件',
 sub='信販会社ごとに、入れる金額と使える車が決まっている',
 learn=['プレミアの金額の計算のしかた（計算例つき）', 'USS・リローン・モデルクレジット・ICTの金額', '会社ごとの車両条件'],
 body=f'''
<h2>プレミアの金額</h2>
<p>プレミアの車両本体価格（税抜）は、仮車両の業販価格から次の式で出します。<b>このやり方に統一</b>しています。</p>
<div class="calc"><div class="ch">計算式</div>
<div class="cr"><span>車両本体価格（税抜）</span><span class="n">＝ 業販価格 × 1.1 ＋ 115万円 − 26万円</span></div>
<div class="cr"><span>付属品</span><span class="n">8万円</span></div>
<div class="cr"><span>諸費用</span><span class="n">18万円</span></div>
<div class="cr"><span>実質年率</span><span class="n">13.9%</span></div>
<div class="cr"><span>支払回数</span><span class="n">72回</span></div>
</div>
<div class="calc"><div class="ch">計算例：業販価格が100万円の仮車両</div>
<div class="cr"><span>① 業販価格 × 1.1</span><span class="n">100万円 × 1.1 ＝ 110万円</span></div>
<div class="cr"><span>② ①に115万円を足す</span><span class="n">110万円 ＋ 115万円 ＝ 225万円</span></div>
<div class="cr"><span>③ ②から26万円を引く</span><span class="n">225万円 − 26万円 ＝ 199万円</span></div>
<div class="cr tot"><span>車両本体価格（税抜）に入れる金額</span><span class="n">199万円</span></div>
<div class="cn">付属品の欄には8万円、諸費用の欄には18万円を入れる。業販価格100万円は説明のための例です。</div>
</div>

<h2>そのほかの会社の金額</h2>
<div class="tw"><table class="t">
<thead><tr><th>信販会社</th><th>入れる金額</th></tr></thead>
<tbody>
<tr><th>USS</th><td>金利：MCCSなしは7.5%、MCCSありは13.9%。最大84回、年式で回数制限あり<br>仮審査の固定値：付属品10万円、諸費用（軽15万円・普通車10万円）、車検・整備費用（軽10万円・普通車15万円）</td></tr>
<tr><th>リローン</th><td>総支払額の10〜13%を残価に設定し、自動車税を組み込む。販売価格がお客様の年収を超えないようにする。くわしくは<a href="08.html">リローンのページ</a></td></tr>
<tr><th>モデルクレジット</th><td>車両総額50万〜300万円</td></tr>
<tr><th>ICT</th><td>お客様ごとの与信枠（車両代金）が支払総額の上限。中古車は6年（72か月）、新車は7年（84か月）のリース</td></tr>
</tbody></table></div>
<div class="box"><b>販売価格・月額のこと</b>販売価格の出し方、月額早見表、月予算から出す販売価格の上限は、第4章「予算の出し方」「審査基準と月額の確認」を見ます。</div>

<h2>会社ごとの車両条件</h2>
<p>仮車両は、かける会社の条件に合っていないといけません。リローン・ICTに進むときは、条件に合う車に替えます。</p>
<div class="tw"><table class="t">
<thead><tr><th>信販会社</th><th>国産車</th><th>外車</th><th>その他の条件</th></tr></thead>
<tbody>
<tr><th>プレミア</th><td class="c">○</td><td class="c">○<br><small>審査は厳しい</small></td><td>—</td></tr>
<tr><th>USS</th><td class="c">○</td><td class="c">×</td><td>支払年数によって初度登録の縛りあり。MCCSの適合車種か確認が必要</td></tr>
<tr><th>リローン</th><td class="c">○</td><td class="c">×</td><td>初度登録から15年未満、15万km以下。レクサスと2ドアスポーツは不可</td></tr>
<tr><th>モデルクレジット</th><td colspan="2">—</td><td>リース満了時に13年落ちまで（例：7年リースなら6年落ちまで）</td></tr>
<tr><th>ICT</th><td class="c">○<br><small>レクサス除く</small></td><td class="c">×</td><td>10年落ち以内、10万km以下、2000ccまで（アルファード、ヴェルファイア、ハイエース2.0ガソリンは可）。AT限定。スポーツカー・クーペ・セダン・軽トラ・改造車・電気自動車は不可</td></tr>
</tbody></table></div>
''',
 key=['プレミアは「業販価格×1.1＋115万−26万」、付属品8万・諸費用18万・13.9%・72回', 'USSは固定値あり。リローンは残価10〜13%と自動車税', '会社ごとに使える車が違う。合わなければ仮車両を替える']))

# ---------------------------------------------------------------- 6
P.append(dict(slug='06', grp='各社の申込', title='プレミアの申込',
 sub='最初にかける会社。画面の順番と入力の注意',
 learn=['プレミアへの名乗り方', '申し込める方の条件', '画面の順番', '結果の種類と意味'],
 body=f'''
<div class="cards">
 <div class="card"><b>かける順番</b><span class="v">1番目</span><span>1日目</span></div>
 <div class="card"><b>名乗り</b><span class="v" style="font-size:15px">モビリティアンサーホールディングス</span><span>契約名義がモビリティのため。お客様への名乗りは媒体名</span></div>
 <div class="card"><b>添付書類</b><span class="v">なしで可</span><span>外国籍の方は免許証表裏＋在留カード表裏</span></div>
 <div class="card"><b>作業の目安</b><span class="v">10分</span></div>
</div>

<h2>申し込める方</h2>
<ul>
<li>18歳以上・完済時75歳未満</li>
<li>障害年金のみは不可（老齢・厚生年金なら可）</li>
<li>免許証に刺青が写っている方は本審査NG</li>
<li>20歳未満は「金利込み200万円まで」の条件が付きやすい</li>
</ul>

<h2>画面の順番</h2>
<ol class="st">
<li><b>ログインして「クレジット」→「新規クレジット申込」</b>お客様名・販売担当者名を入れ、「通常分割払」を選びます。</li>
<li><b>「通常オート」「中古車」を選ぶ</b>選ぶたびに画面が更新されるので、<b>1つずつ</b>選びます。</li>
<li><b>金額を入れる</b><a href="05.html">審査の金額設定</a>のとおりに入れ、試算条件を確認します。{fig('fig3-E.jpg', 'プレミアの金額の入力画面')}</li>
<li><b>車両情報を入れる</b>※印の必須項目だけで大丈夫です。</li>
<li><b>「店頭にてお申込を継続される場合」を選ぶ</b>{fig('fig3-F.jpg', '「店頭にてお申込を継続される場合」を選ぶ')}</li>
<li><b>同意画面で「販売店さまに代理入力を依頼」にチェック</b>必ずチェックします。{fig('fig3-G.jpg', '同意画面で「販売店さまに代理入力を依頼」に必ずチェック')}</li>
<li><b>お客様情報を入れる</b>※印の項目だけ。携帯電話は必須です。</li>
<li><b>「審査申込」→「申込書ダウンロードと審査申込を行う」→「自動審査を行う」</b>申込の選択は「審査申込」です。<b>本申込にはしません。</b></li>
</ol>
<div class="box ok"><b>画面の写真で確認したいとき</b><a href="../../m/premier.html">プレミアの画面つき手順書</a>に、12の手順を画面の写真つきで載せています。</div>

<h2>入力の注意</h2>
<div class="cards">
 <div class="card" style="--c:var(--warn)"><b>名前の漢字</b><span>免許証と同じにする（髙・高、﨑・崎など）</span></div>
 <div class="card" style="--c:var(--warn)"><b>走行距離・居住年数</b><span>繰り上げる（例：2.3万km → 3万km）</span></div>
</div>

<h2>結果の見方</h2>
<p>自動で可決になることはほとんどありません。「審査中」なら、<b>翌日12時以降</b>に結果が反映されます（信販会社からの連絡待ち）。結果は20時まで、審査中の案件は電話で回答が来ます。</p>
<figure class="dg"><figcaption>結果は3種類</figcaption>
<div class="status" style="grid-template-columns:repeat(3,minmax(0,1fr))">
 <div class="g"><b>単独可決</b>可決。kintoneでも「単独可決」を選ぶ</div>
 <div class="g"><b>シフト可決</b>可決。条件は金利13.9%、300万円まで</div>
 <div class="r"><b>お見送り</b>否決。USSも否決ならリローンへ</div>
</div></figure>
''',
 key=['名乗りは「モビリティアンサーホールディングス」', '「代理入力を依頼」に必ずチェック、本申込にしない', '名前は免許証の漢字、走行距離・居住年数は繰り上げ', '「審査中」は翌日12時以降に結果']))

# ---------------------------------------------------------------- 7
P.append(dict(slug='07', grp='各社の申込', title='USSの申込',
 sub='収入証明がある方だけ、プレミアと同時にかける',
 learn=['USSにかけられる方', '必要な書類', '画面の順番と入力の決まり', 'MCCSのこと'],
 body=f'''
<div class="cards">
 <div class="card"><b>かける順番</b><span class="v">1番目</span><span>プレミアと同時（収入証明がある方だけ）</span></div>
 <div class="card"><b>名乗り</b><span class="v" style="font-size:15px">九州レンタリースサービス</span><span>九州レンタ契約のため</span></div>
 <div class="card"><b>回答</b><span class="v">15時まで→当日</span><span>15時以降は翌日。日祝以外ほぼ稼働</span></div>
 <div class="card"><b>作業の目安</b><span class="v">10分</span></div>
</div>

<h2>申し込める方</h2>
<ul>
<li>20歳以上・完済時65歳未満（18〜19歳は保証人が必須）</li>
<li>年金のみは不可</li>
<li>国産車のみ。最大84回（年式で制限）</li>
<li>他店で申込中だとエラーになり、申し込めない</li>
</ul>

<h2>必要な書類</h2>
<div class="cards">
 <div class="card">{icon('card')}<b>免許証の表・裏</b></div>
 <div class="card">{icon('doc')}<b>直近1か月の給与明細</b><span>個人事業主は前年の確定申告書（受付日時の記載か受信通知が必要）</span></div>
 <div class="card" style="--c:var(--warn)">{icon('stop')}<b>源泉徴収票は不可</b></div>
</div>

<h2>画面の順番</h2>
<ol class="st">
<li><b>審査の前に、USSシートに入力する</b>共有の重複チェックシート（USSシート）に入れます。名前が赤くなれば、グループ内で審査歴があります（<a href="03.html">書類と重複の確認</a>）。</li>
<li><b>ログイン →「申込管理」→「＋新規審査申込」</b></li>
<li><b>「個人」を選び、保証人あり・なし、免許証番号を入れる</b>{fig('fig3-H.jpg', 'USSの新規審査申込の最初の画面')}</li>
<li><b>「このまま加盟店ページで入力」を選ぶ</b></li>
<li><b>赤い必須項目をすべて入れる</b>勤務先は<b>必ず「本社」の住所・電話番号</b>を入れます。</li>
<li><b>車両情報を入れる</b>MCCS＝あり、リモートスターター＝なし、役務＝なし。{fig('fig3-I.jpg', 'USSのMCCS情報の入力')}</li>
<li><b>「本人確認の方法」で入力・添付して「申し込む」</b></li>
</ol>
<div class="box ok"><b>画面の写真で確認したいとき</b><a href="../../m/uss.html">USSの画面つき手順書</a>を見てください。</div>

<h2>MCCSとは</h2>
<div class="ill">{ICON['car']}<p>USSで車に付ける<b>エンジン停止装置</b>です。支払いが1日でも遅れると、支払うまでエンジンが止まります。この装置の費用として<b>88,000円</b>がかかります。お客様には契約のときに必ず伝えます（別紙「信販会社ごとの契約の違い」）。</p></div>

<h2>結果と注意</h2>
<div class="box warn"><b>少しの違いでも不備で返却される</b>入力は1つずつ見直してから申し込みます。</div>
<ul>
<li>減額可決がよく出るので、可決金額は<b>回答どおりに</b>記録する</li>
<li>結果は「120以上可決」「120未満可決」。kintoneでも同じ言葉を選ぶ</li>
</ul>
''',
 key=['収入証明がある方だけ、プレミアと同時に', '名乗りは「九州レンタリースサービス」', '勤務先は本社の住所・電話番号、MCCS＝あり', '可決金額は回答どおりに記録']))

# ---------------------------------------------------------------- 8
P.append(dict(slug='08', grp='各社の申込', title='リローンの申込',
 sub='プレミア・USSが両方否決なら、翌日にかける',
 learn=['リローンにかけられる方', '見積フォーマットの作り方（計算例つき）', 'メールの送り方', '提出前チェック14項目'],
 body=f'''
<div class="cards">
 <div class="card"><b>かける順番</b><span class="v">2番目</span><span>2日目</span></div>
 <div class="card"><b>リース期間</b><span class="v">6年（72回）</span><span>3・4・6・7年のうち原則6年に統一</span></div>
 <div class="card"><b>残価</b><span class="v">10〜13%</span><span>総支払額に対して</span></div>
 <div class="card"><b>申込方法</b><span class="v">メール</span><span>Excelの申込シート＋免許証</span></div>
</div>

<h2>申し込める方</h2>
<ul>
<li>18歳以上65歳未満。年金のみは不可</li>
<li>障碍者の方は審査しない</li>
<li>外国籍の方は永住権が必須</li>
<li>自動車に関わる仕事（ディーラー・ガソスタ・鈑金・整備・レンタカーなど）はNG</li>
</ul>

<h2>申込の流れ</h2>
<figure class="dg"><figcaption>重複チェックからメール送信まで</figcaption>
<div class="chain"><div><b>①重複チェック</b>システムで確認</div><div><b>②ファイル名</b>お客様名に変える</div><div><b>③見積りシート</b>金額を入れる</div><div><b>④入力シート</b>お客様の情報</div><div><b>⑤提出前チェック</b>14項目</div><div class="g"><b>⑥メール送信</b>営業事務のPCから</div></div>
</figure>

<ol class="st">
<li><b>重複チェックシートにフルネームを入れる</b>姓と名の間にスペースは入れません。赤くなり同一人物なら、グループ内で審査済みのため不可（1か月以上たっていれば可）。{fig('fig3-J.jpg', 'リローンの重複チェックシステム')}</li>
<li><b>リローン見積フォーマット（現行2606）のファイル名を、お客様名に変える</b></li>
<li><b>リース見積りシートを入れる</b>
<div class="tw"><table class="t">
<tbody>
<tr><th>担当者</th><td>自分</td></tr>
<tr><th>希望納車日</th><td>審査日から1〜1.5か月後</td></tr>
<tr><th>状態</th><td>中古車</td></tr>
<tr><th>型式</th><td>仮車両の型式</td></tr>
<tr><th>①商談価格</th><td>販売価格 − 20万円</td></tr>
<tr><th>②リース斡旋手数料</th><td>20万円（固定）</td></tr>
<tr><th>頭金</th><td>0</td></tr>
<tr><th>リース期間・残価</th><td><b>先にリース期間を6年にしてから</b>残価を設定する</td></tr>
<tr><th>自動車税</th><td>6年分</td></tr>
</tbody></table></div>
<div class="box tip"><b>①と②の関係</b>商談価格（販売価格−20万円）と斡旋手数料（20万円）を足すと、販売価格と同じ金額になります。例：販売価格200万円なら、商談価格180万円＋斡旋手数料20万円。</div>
{fig('fig3-K.jpg', 'リース見積フォーマット')}</li>
<li><b>入力シートを入れる</b>
<ul>
<li>英数字は半角、それ以外は全角</li>
<li>世帯年収が個人年収を下回らないようにする</li>
<li>備考に、新規・乗換・増車と、購入理由・審査不安のネガ／ポジ要素を50文字以内で書く（書き方は<a href="02.html">信販会社の選び方</a>の「1文にまとめる」）</li>
</ul>
<div class="calc"><div class="ch">計算例：融資希望額と希望分割金額</div>
<div class="cr"><span>見積総額</span><span class="n">3,756,357円</span></div>
<div class="cr tot"><span>融資希望額（1万円単位を繰り上げ）</span><span class="n">376</span></div>
<div class="cr"><span>月額リース料</span><span class="n">53,560円</span></div>
<div class="cr tot"><span>希望分割金額（5千円単位で切り上げ）</span><span class="n">5.5万</span></div>
<div class="cn">L列には、希望回数72、希望分割金額、家賃を入れる。</div>
</div></li>
<li><b>提出前チェックをする</b>下のチェックリストで、「いいえ」が1つでもあれば止めます。</li>
<li><b>営業事務のPCからメールで送る</b>
<div class="tw"><table class="t"><tbody>
<tr><th>件名</th><td>【仮審査】【〇〇 〇〇 様】【部署名】【担当者名】</td></tr>
<tr><th>本文</th><td>定型文（あいさつ・添付書類の一覧・署名）</td></tr>
<tr><th>CC</th><td>部署で決まった宛先（石丸さん・システム）</td></tr>
<tr><th>添付</th><td>Excelと免許証表裏（jpeg）。<b style="color:var(--warn)">zipはNG</b></td></tr>
</tbody></table></div>
{fig('fig3-L.jpg', '仮審査メールの例')}</li>
</ol>

<h2>提出前チェック</h2>
<p>「いいえ」が1つでもあれば、送らずに止めます。</p>
<ul class="chk">
<li>レクサス・2ドアスポーツでない</li><li>初度登録から15年未満</li><li>年収を超える販売価格でない</li><li>自動車税が正しい</li><li>残価が10〜13%</li><li>リース期間が6年</li><li>年収200万円超</li><li>18〜64歳</li><li>免許証番号の一番右の桁が3未満</li><li>免許証の有効期限が1か月以上ある</li><li>自動車関係の職業でない</li><li>障碍者でない</li><li>外国籍の方は永住権あり</li><li>誤字・未入力がない</li>
</ul>
<div class="box ok"><b>画面の写真で確認したいとき</b><a href="../../m/reloan.html">リローンの画面つき手順書</a>を見てください。回答は当日ですが時間は不規則です。日祝は休み、土曜は本審査が行われることもあります。</div>
''',
 key=['リース期間6年・72回・残価10〜13%・自動車税6年分', '商談価格＝販売価格−20万、斡旋手数料20万', '融資希望額は1万円単位で繰り上げ、分割金額は5千円単位で切り上げ', '提出前チェックで「いいえ」が1つでもあれば止める', '添付はExcelと免許証（jpeg）。zipはNG']))

# ---------------------------------------------------------------- 9
P.append(dict(slug='09', grp='各社の申込', title='モデルクレジットの申込',
 sub='手書きの依頼書をFAXかLINEグループで送る',
 learn=['モデルクレジットに向いているお客様', '申込のしかた', '金額と車の条件'],
 body=f'''
<div class="cards">
 <div class="card"><b>エリア</b><span class="v">九州・中国</span><span>原則</span></div>
 <div class="card"><b>車両総額</b><span class="v">50万〜300万円</span></div>
 <div class="card"><b>車の年式</b><span class="v">満了時13年落ちまで</span><span>例：7年リースなら6年落ちまで</span></div>
 <div class="card"><b>作業の目安</b><span class="v">10分</span><span>手書きのため</span></div>
</div>
<h2>向いているお客様</h2>
<p>法的手続きを終えた方、軽い延滞・過去の延滞がある方です。</p>
<h2>申込のしかた</h2>
<div class="chain"><div>{ICON['doc'].replace('<svg','<svg style="height:34px;display:block"')}<b>依頼書を手書きする</b>お申込与信審査依頼書</div><div><b>書類をそろえる</b>見積書・免許証の表裏など</div><div class="g"><b>送る</b>FAXか、指定のLINEグループ</div></div>
<p>結果は、LINEグループに連絡が来ます（時間の決まりはありません）。</p>
''',
 key=['原則、九州・中国エリア', '依頼書は手書き。見積書・免許証表裏と一緒に送る', '結果はLINEグループに来る']))

# ---------------------------------------------------------------- 10
P.append(dict(slug='10', grp='各社の申込', title='ICT（ノレル）の申込と審査',
 sub='リローンも否決なら、最後の受け皿としてICTへ送客する',
 learn=['ICTとはどんな商品か', '申し込める方・契約できないもの', '申込の流れ', 'ステータスとAI与信スコアの見方'],
 body=f'''
<div class="ill">{ICON['phone']}<p>ICT（ノレル）は、ガリバーの子会社ICTのリース商品です。AIの独自基準（AI与信スコア）で審査します。通常の信販で難しい方の<b>最後の受け皿</b>です。</p></div>
<div class="box warn"><b>信用回復にはならない</b>ICTはCICに載らないので、信用回復にはなりません。ICTで可決した方に「信用回復」の話はしません。</div>

<h2>申し込める方・契約できないもの</h2>
<div class="tw"><table class="t">
<thead><tr><th>区分</th><th>内容</th></tr></thead>
<tbody>
<tr><th>利用できない方</th><td>20歳未満・68歳以上／定住権・永住権がない方（在留期間中の契約なら可）／債務整理の予定・手続き中／自治体の承諾書がない生活保護受給者／反社会的勢力／犯罪歴／ICTで未払い歴のある方</td></tr>
<tr><th>契約できないもの</th><td>法人契約、業務用ナンバー（黒・緑）、輸入車</td></tr>
<tr><th>車の条件</th><td>国産車のみ（レクサス除く）、10年落ち以内、10万km以下、2000ccまで（アルファード、ヴェルファイア、ハイエース2.0ガソリンは可）、AT限定。スポーツカー・クーペ・セダン・軽トラ・改造車・電気自動車は不可</td></tr>
</tbody></table></div>

<h2>申込の流れ</h2>
<figure class="dg"><figcaption>案内文から可決まで</figcaption>
<div class="chain"><div><b>①案内文を送る</b>お客様へ</div><div><b>②「リース希望」</b>返信が来る</div><div><b>③審査フォーム</b>入力して申込</div><div><b>④電話連絡許可</b>OKにして更新</div><div><b>⑤SMS・電話</b>ICTからお客様へ（11〜19時）</div><div class="g"><b>⑥見積作成可能</b>＝可決</div></div>
</figure>
<ol class="st">
<li><b>お客様にICTの案内文を送る</b>希望されたら「リース希望」と返信が来ます。返信が来てから申し込みます。</li>
<li><b>かんたん審査フォームを入れる</b>見積番号は空欄、担当者名・連絡先は自分。免許証番号は12桁。同意して「審査申込する」を押します。{fig('fig3-M.jpg', 'かんたん審査フォーム（入力例は架空）')}
<div class="tw"><table class="t"><tbody>
<tr><th>居住年数・勤続年数</th><td>「か月」は切り上げ（例：5年1か月 → 6年）</td></tr>
<tr><th>クレジットカード</th><td>デビット・プリペイド、枠が10万円未満のカードは「持っていない」</td></tr>
<tr><th>派遣社員</th><td>派遣元の会社で入力し、出向・派遣を「有」</td></tr>
</tbody></table></div></li>
<li><b>ノレルの管理システムで「電話連絡許可」をOKにする</b>「詳細」から「電話連絡許可」をOKにして「更新する」を押します。</li>
<li><b>お客様に連絡が来ることを伝えておく</b>お客様にSMSが届き、規約に同意するとICTから電話が入ります（11〜19時）。<b>事前に伝えておきます。</b></li>
</ol>
<div class="box ok"><b>画面の写真で確認したいとき</b><a href="../../m/ict.html">ICTの画面つき手順書</a>に、申込から見積まで12の手順を載せています。</div>

<h2>ステータスの見方</h2>
<figure class="dg"><figcaption>ステータスは4種類。「見積作成可能」が可決</figcaption>
<div class="status">
<div><b>審査規約同意待ち</b>お客様がSMSの規約に同意するのを待っている</div>
<div><b>ヒアリング待ち</b>ICTからお客様への電話を待っている</div>
<div class="r"><b>ヒアリングNG</b>否決</div>
<div class="g"><b>見積作成可能</b>可決。与信枠（車両代金）もこの画面で確認する</div>
</div></figure>
{fig('fig3-P.jpg', '「見積作成可能」になれば可決。与信枠もここで見る')}
<p>否決のときは、「提供可能サービス」が「サービス提供不可」になります。</p>
{fig('fig3-Q.jpg', '否決のときの表示（サービス提供不可）')}

<h2>AI与信スコア</h2>
<figure class="dg"><figcaption>スコアで、案内できる車が変わる</figcaption>
<div class="bands">
<div style="flex:1;background:#b42318"><b>307以下</b>ZOOM面談で個別判断</div>
<div style="flex:1;background:#b45309"><b>308〜409</b>中古車のみ</div>
<div style="flex:1;background:#0f7a5a"><b>410以上</b>新車・中古車とも可</div>
</div></figure>
''',
 key=['ICTは最後の受け皿。CICに載らず信用回復にはならない', '「リース希望」の返信が来てから申し込む', '申込後に「電話連絡許可」をOKにする', '「見積作成可能」＝可決。与信枠を確認']))

# ---------------------------------------------------------------- 11
P.append(dict(slug='11', grp='各社の申込', title='ICTの見積から納車まで',
 sub='可決のあと、見積・契約・申込金・納車で気をつけること',
 learn=['見積を作るときの決まり', 'AA（オークション）で仕入れるときの決まり', '申込金と初回引き落としの時期', '納車までにそろえる3つのこと'],
 body=f'''
<h2>全体の流れ</h2>
<figure class="dg"><figcaption>見積から支払いまで</figcaption>
<div class="chain"><div><b>見積を作る</b>出品表・見積書を添付</div><div><b>契約書作成依頼</b>ボタンを押す</div><div><b>見積審査・本審査</b></div><div><b>契約・申込金</b>14日以内に振込</div><div><b>納車</b>3点がそろってから</div><div class="g"><b>支払い</b>翌月20日</div></div>
</figure>

<h2>見積を作るとき</h2>
<ul>
<li>市場相場と大きく違う価格は否認される</li>
<li>諸費用は、システム上25万円まで</li>
<li>見積のときに、出品表・AIS評価書と見積書を提出する</li>
<li><b>「契約書作成依頼」のボタンを必ず押す</b>（見積審査・本審査のきっかけになる）</li>
</ul>
{fig('ict/13.jpg', '見積一覧の「契約書作成依頼」ボタン（顧客名は黒塗り）')}
<h3>見積が「否認」になったとき</h3>
<p>「上限総額〇万円まで」「最終審査でZOOM面談が必要」と出たら、その金額に合わせて車を選び直し、ZOOM面談の案内をします。</p>
{fig('fig3-R.jpg', '見積書の審査で「否認」になった例')}

<h2>AA（オークション）で仕入れるとき</h2>
<div class="cards">
 <div class="card"><b>評価点</b><span class="v">3.5以上</span></div>
 <div class="card"><b>買い方</b><span class="v" style="font-size:16px">ワンプライスもセリも可</span></div>
 <div class="card" style="--c:var(--warn)"><b>落札のタイミング</b><span>本審査可決後、<b>ICTの許可が降りてから</b></span></div>
 <div class="card" style="--c:var(--warn)"><b>キャンセルのとき</b><span>納車前キャンセル時のAA仕入れ負担は<b>販売店</b></span></div>
</div>

<h2>申込金と初回引き落とし</h2>
<div class="cards">
 <div class="card">{icon('yen')}<b>申込金</b><span class="v">リース料2か月分</span><span>契約書発行から14日以内に振込</span></div>
 <div class="card">{icon('clock')}<b>初回引き落とし</b><span class="v">登録日の翌々月5日</span></div>
</div>
<figure class="dg"><figcaption>例：1月10日に登録した場合</figcaption>
<div class="chain"><div><b>1月10日</b>登録</div><div><b>2月</b>引き落としなし</div><div class="g"><b>3月5日</b>初回引き落とし</div></div>
</figure>
<div class="box warn"><b>お客様に必ず伝えること</b><ul><li>契約後のキャンセルはできない</li><li>中途解約も原則できない</li><li>GPSを取り付ける</li></ul></div>

<h2>納車まで・納車後</h2>
<p>次の3点が完了したら、納車手続きに進みます。</p>
<div class="cards">
 <div class="card">{icon('doc')}<b>①契約書</b><span>署名・押印済み</span></div>
 <div class="card">{icon('card')}<b>②引落口座の登録</b></div>
 <div class="card">{icon('yen')}<b>③申込金の支払い</b></div>
</div>
<p>納車後は、名義変更後に車検証・自賠責・リサイクル券を共有し、物件受領証と任意保険証券（<b>車両保険必須</b>）を提出します。月末集計で、翌月20日に支払いがあります（第10章）。</p>
''',
 key=['「契約書作成依頼」ボタンを必ず押す', 'AAは評価点3.5以上、ICTの許可が降りてから落札', '申込金はリース料2か月分を14日以内、初回引き落としは登録日の翌々月5日', '契約書・口座登録・申込金の3点がそろったら納車へ']))

# ---------------------------------------------------------------- 12
P.append(dict(slug='12', grp='結果と引継ぎ', title='結果の確認とkintoneへの記録',
 sub='いつ結果が出るか、kintoneに何を入れるか',
 learn=['会社ごとの回答の時間', 'kintoneに入れる項目', '結果の選び方'],
 body=f'''
<h2>回答の時間</h2>
<div class="tw"><table class="t">
<thead><tr><th>信販会社</th><th>回答</th><th>作業の目安</th></tr></thead>
<tbody>
<tr><th>プレミア</th><td>入力はいつでも可。結果は20時まで。審査中の案件は電話で回答。「審査中」なら翌日12時以降に反映</td><td class="c">10分</td></tr>
<tr><th>USS</th><td>15時までの申込は当日回答、15時以降は翌日。日祝以外ほぼ稼働</td><td class="c">10分</td></tr>
<tr><th>リローン</th><td>当日回答だが不規則。日祝は休み。土曜は本審査が行われることもある</td><td class="c">10分</td></tr>
<tr><th>モデルクレジット</th><td>結果はLINEグループに連絡（時間の決まりなし）</td><td class="c">10分</td></tr>
<tr><th>ICT</th><td>ICT社の聞き取り次第</td><td class="c">10分</td></tr>
</tbody></table></div>
<figure class="dg"><figcaption>1日の中で結果が来る時間（プレミアとUSS）</figcaption>
<div class="clock">
 <span>プレミア</span><div class="bar2"><span style="left:0;width:91.6%;background:#1d5ea8">いつでも入力可 ／ 結果は20時まで</span></div>
 <span>USS</span><div class="bar2"><span style="left:0;width:62.5%;background:#0f7a5a">15時までの申込 → 当日回答</span><span style="left:62.5%;width:37.5%;background:#94a3b8">15時以降 → 翌日</span></div>
 <span></span><div class="ax"><span>0時</span><span>6時</span><span>12時</span><span>15時</span><span>20時</span><span>24時</span></div>
</div></figure>

<h2>kintoneに入れる</h2>
<div class="ill">{ICON['pc']}<p>審査をしたら、kintoneの審査履歴に入れます。<b>「kintoneに書いていない＝やっていない」</b>と見なされます。</p></div>
<div class="cards">
<div class="card"><b>審査担当</b><span>必ず入れる</span></div><div class="card"><b>車種・年式・走行距離</b><span>仮車両の情報</span></div><div class="card"><b>審査金額・審査日</b></div><div class="card"><b>信販会社</b></div><div class="card"><b>結果</b><span>下の表で選ぶ</span></div><div class="card"><b>可決日・可決金額</b><span>回答どおりに</span></div>
</div>

<h2>結果の選び方</h2>
<div class="tw"><table class="t">
<thead><tr><th>場合</th><th>kintoneで選ぶもの</th></tr></thead>
<tbody>
<tr><th>プレミアで可決</th><td>「単独可決」か「シフト可決」</td></tr>
<tr><th>USSで可決</th><td>「120以上可決」か「120未満可決」（可決金額は回答どおり）</td></tr>
<tr><th>そのほかの会社で可決</th><td>「可決」</td></tr>
<tr><th>保証人が条件</th><td>「保証人待ち」（空白にしない）</td></tr>
<tr><th>通らなかった</th><td>「否決」</td></tr>
</tbody></table></div>
''',
 key=['結果は翌日に必ず確認（USSは15時までなら当日）', '審査をしたらkintoneの審査履歴に全部入れる', '保証人が条件なら「保証人待ち」。空白にしない']))

# ---------------------------------------------------------------- 13
P.append(dict(slug='13', grp='結果と引継ぎ', title='可決の数え方・報告・引継ぎ',
 sub='どこからが「可決」か、誰に何を渡すか',
 learn=['可決と否決の数え方', 'アポインターとクローザーの役割分担', '可決報告テンプレート', 'クローザーが電話の前にやること'],
 body=f'''
<h2>可決の数え方</h2>
<p>考え方は<b>「自分たちの努力でなんとかなるものは可決、なんとかならないものは否決」</b>です。</p>
<figure class="dg"><figcaption>条件が付いたときの数え方</figcaption>
<div class="tree">
<div class="q"><div class="qq">条件付き可決<small>例：総額300万円まで、緊急連絡先を配偶者にする</small></div><div class="aa">可決として数える</div></div>
<div class="q"><div class="qq">保証人条件付き可決<small>保証人が付けば通る</small></div><div class="aa r">否決として数える。kintoneは「保証人待ち」</div></div>
<div class="q"><div class="qq">保証人を確保して、再審査でOKが出た</div><div class="aa">その時点で可決</div></div>
</div></figure>
<div class="box why"><b>なぜ保証人条件付きは否決なのか</b>保証人条件付きを可決に数えると、「可決数の割に成約率が低い」というずれが出るからです。可決数は、純粋な可決だけで数えます。</div>

<h2>役割分担</h2>
<div class="tw"><table class="t">
<thead><tr><th>やること</th><th>担当</th></tr></thead>
<tbody>
<tr><td>保証人情報の取得</td><td><span class="who ap">アポインター</span></td></tr>
<tr><td>オートローン完済証明の確認・整理</td><td><span class="who cl">クローザー</span></td></tr>
<tr><td>緊急連絡先の確認（商談の終盤に名前と電話番号だけ）</td><td><span class="who cl">クローザー</span></td></tr>
<tr><td>条件の確定とお客様への提示</td><td><span class="who cl">クローザー</span></td></tr>
</tbody></table></div>
<div class="box warn"><b>アポインターは確約しない</b>アポインターは、可決・否決の最終判断やお客様への確約をしません。</div>

<h2>可決を報告する</h2>
<p>可決が出たら、すぐ次のテンプレートで報告します。<b>どのローンで、いつ可決したか</b>が一番大事です。kintoneの対応履歴にも同じ内容を残します。</p>
<pre class="tmpl">【審査可決のご報告】
お客様名：〇〇 〇〇 様（管理番号：〇〇）
可決ローン：〇〇（プレミア／USS／リローン／ICT）
審査日：〇月〇日
補足（枠・条件など）：〇〇
→ 次の商談対応をお願いします。</pre>

<h2>クローザーへ渡すもの</h2>
<div class="cards">
<div class="card"><b>可決した会社</b></div><div class="card"><b>総額の上限</b></div><div class="card"><b>条件</b><span>緊急連絡先など</span></div><div class="card"><b>申込時の希望月額</b><span>リローンのとき</span></div>
</div>
<p>引継ぎシートで渡します。</p>

<h2>クローザーが電話の前にやること</h2>
<ol class="st">
<li><b>条件を自分の目で再確認する</b>例：車両価格そのままの金額で可決が出ていて、粗利が取れない など。</li>
<li><b>お客様とのやり取りを最初から全部見直す</b>LINE・電話のメモを全部見ます。</li>
<li><b>可決から30分以内にお客様へ電話する</b>くわしくは第4章「初動」。</li>
</ol>
''',
 key=['条件付き可決は可決、保証人条件付き可決は否決（保証人待ち）', '可決したらテンプレートですぐ報告、kintoneにも残す', 'アポインターは確約しない。条件の確定はクローザー', 'クローザーは条件とやり取りを見直してから、30分以内に電話']))

# ---------------------------------------------------------------- 14
P.append(dict(slug='14', grp='結果と引継ぎ', title='守ること・よくある間違い',
 sub='審査で絶対にやってはいけないこと',
 learn=['アポインターがやってはいけない案内', '運用上の注意', 'この章のまとめテスト'],
 body=f'''
<h2>やってはいけない案内</h2>
<div class="ng">
<div><b>「審査通りました」「それなら行けます」と言う</b><span>本審査前・条件確定前には言わない。条件の確定と提示はクローザーが行う</span></div>
<div><b>「通りました、営業に回します」と伝える</b><span>保証人の可否だけを見て伝えない。保証人条件付きは、まだ否決</span></div>
<div><b>変わった総額のまま案内する</b><span>申込時の総額が条件付きで変わっているのに、そのまま案内しない</span></div>
<div><b>ICTで可決した方に「信用回復」の話をする</b><span>ICTはCICに載らないので、信用回復にはならない</span></div>
</div>

<h2>運用上の注意</h2>
<div class="box"><ul>
<li>ログインID・パスワードと担当者の携帯番号は、配布用マニュアルには載せず別で管理する</li>
<li>1人のミスが、すべてのアカウントや売上を台無しにする。審査では細かいミスがないよう、細心の注意を払う</li>
<li>無料のAIにお客様の情報を貼らない</li>
</ul></div>

<h2>まとめテスト</h2>
<p>答えを考えてから、押して確認してください。</p>
<details class="box"><summary><b>問1　収入証明がある方。1日目にかけるのはどこ？</b></summary><p style="margin-top:8px">プレミアとUSSの2社を同時に。→ <a href="01.html">審査の全体像と順番</a></p></details>
<details class="box"><summary><b>問2　仮車両の検索結果が10台以下だったら？</b></summary><p style="margin-top:8px">アイオークで探し直す。→ <a href="04.html">仮車両の選び方</a></p></details>
<details class="box"><summary><b>問3　業販価格80万円の仮車両。プレミアの車両本体価格（税抜）は？</b></summary><p style="margin-top:8px">80万×1.1＝88万、＋115万＝203万、−26万＝<b>177万円</b>。→ <a href="05.html">審査の金額設定</a></p></details>
<details class="box"><summary><b>問4　リローンのメールに、免許証の画像をzipでまとめて添付してよい？</b></summary><p style="margin-top:8px">ダメ。Excelと免許証表裏（jpeg）をそのまま添付する。→ <a href="08.html">リローンの申込</a></p></details>
<details class="box"><summary><b>問5　保証人条件付きで可決。kintoneの結果は？</b></summary><p style="margin-top:8px">「保証人待ち」。可決の数には入れない。→ <a href="13.html">可決の数え方</a></p></details>
''',
 key=['条件が決まる前に「通りました」と言わない', 'ICTの方に信用回復の話をしない', '1人のミスが全体を台無しにする。細かいミスを防ぐ']))
