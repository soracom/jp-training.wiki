# [101] SORACOM アカウント作成
ここでは、SORACOM ユーザーコンソール(以降、ユーザーコンソール)を使用して、SORACOM AirのSIM (以降、Air SIM)をSORACOMのユーザーアカウントに登録します。ユーザーコンソールを使用するために、ユーザーアカウントの作成、および、支払情報の設定(クレジットカード情報)の登録を行います。

## SORACOM ユーザーアカウントの作成と設定
ユーザーコンソールを使用するためには、SORACOMユーザーアカウント(以降、SORACOMアカウント)の作成が必要となります。アカウントの作成には、メールアドレスが必要となります。

## SORACOM アカウントの作成
ユーザーコンソールをご利用するために、SORACOM アカウントを作成します。

https://console.soracom.io/#/signup にアクセスします。
使用する SIM の種類を選択します。日本向けの SORACOM Air SIM を利用する場合は、カバレッジタイプ Japan を選択します。

<img src="https://docs.google.com/drawings/d/11EXdcW0JGpyXNKTHOA-hwbYiW0-oFeHham02FXH8qTQ/pub?w=752&amp;h=318">

「アカウント作成」画面が表示されますのでメールアドレスおよびパスワードを入力します。
また、契約者が個人であるか法人であるかを選び、法人の場合はさらに契約者の情報を入力します。
最後に規約に同意するためのチェックボックスを入れ、「アカウントを作成」ボタンを押します。

[アカウントを作成] ボタンをクリックします。

<img src="https://docs.google.com/drawings/d/1okmdo314gWenLyU2WAO94giRvXUXS8EPe3tUAz5LuRg/pub?w=908&amp;h=680">

複数人でAir SIMの管理を行う場合は、事前にメーリングリストのアドレスを取得するなど、共有のメールアドレスをご利用ください。
下記の画面が表示されるので、メールを確認してください。

<img src="https://docs.google.com/drawings/d/18m_fqPVKjEhIzGeCgUOU1oWqBe6ZY7xbXFISMQ-lZ5w/pub?w=931&amp;h=362">

メールが届いたらリンクをクリックしてください。

<img src="https://docs.google.com/drawings/d/1a2OLvnaOsn39w3pTdnJoUWtq73iRjhS69dZ2yEQb8Hc/pub?w=656&amp;h=410">

自動的にログイン画面に遷移しますので、メールアドレスとパスワードを入力してログインしてください。

## ユーザーコンソールへのログイン
ログイン画面が表示されるので、アカウント作成時に登録したメールアドレスとパスワードを入力し、 [ログイン] ボタンをクリックしてください。(ログイン画面が表示されない場合はブラウザで https://console.soracom.io にアクセスします。)
<img src="https://docs.google.com/drawings/d/1Nvhjk0VsyqlC8MEJLioNK9Q0PAnVMtVrUb6w6UjLlvU/pub?w=685&amp;h=264">

以下のような「SIM管理」画面が表示されたらログイン完了です。引き続き、支払情報の設定に進みましょう！
<img src="https://docs.google.com/drawings/d/1ZFUvZu71zjk3IYtRRlEnbLVTaXVE9N-kM3NMlXlSAu4/pub?w=959&amp;h=255">

## 支払情報の設定
通信料の支払い方法はクレジットカードになります。クレジットカードの情報を登録するには、メイン画面上部のユーザー名から[お支払い方法設定]を開きます。

<img src="https://docs.google.com/drawings/d/105ZR-WUh7Y7GWDftQyyDnRAom3JmOGpoT23uXHPfcRg/pub?w=949&amp;h=422">

お支払方法で各情報を入力し、支払い方法を登録します。

<img src="https://docs.google.com/drawings/d/1YSHdR2KVAN0D0EGTImQ5IW_yc1tMFESWEQgGHzTzJMM/pub?w=623&amp;h=548">

## ユーザーコンソールでの Air SIM の登録

ユーザーコンソールにログインして、Air SIM の登録を行います。左上の [SIM登録] ボタンをクリックします。
<img src="https://docs.google.com/drawings/d/1q6oWbgWIaSjfhfHzCK9ohZnai0-xupWq8D6-YnjwG_M/pub?w=946&amp;h=261">


「SIM登録」画面で、Air SIM の台紙の裏面に貼ってある IMSI と PASSCODE を入力してください。

<img src="https://docs.google.com/drawings/d/12kQhXcX4Pc8mBu9UmbfG4NRNgAGE0eFRTn7ynY5rJks/pub?w=960&amp;h=720">

名前、グループは空欄のままでも構いません。
「技術基準適合証明等について確認しました」チェックボックスを付けてください。
[登録] を押して SIM 登録を完了してください。（複数の Air SIM を続けて登録することも可能です。）

<img src="https://docs.google.com/drawings/d/1uCFEhuD0_lgLTNGcmEpEXT_rh157rmZpRZup_yE6vF4/pub?w=918&amp;h=706">

Air SIM を登録した直後の状態は「準備完了」と表示され、通信可能な状態になっています。ただし、まだセッションは確立されていないので、セッション状態は「オフライン」になっていることを確認してください。

SORACOMではSIMの登録や「使用開始」「休止」「解約」といったモバイル通信の状態の更新をユーザー自身がユーザーコンソールを使用して、実施することが可能です。

なお、初めての通信、もしくは、ユーザーコンソール/APIで使用開始処理を行うことで、状態は「使用中」に変わります。 まだ通信を行いたくない場合は、ユーザーコンソールもしくはAPIで休止処理を行ってください。これにより「休止中」の状態となり通信は行われません。