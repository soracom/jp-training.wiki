# [104] Raspberry Pi を LTE 接続する
ここでは、Raspberry Pi を SORACOM Air SIM と USB モデムを使用して、LTE 接続します。

## 前提条件
以下を完了し、SORACOM アカウントの作成と、Raspberry Pi への SSH 接続が出来ていること

- [101 SORACOM アカウント作成](%5B101%5D-SORACOM-%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E4%BD%9C%E6%88%90)
- [102 Raspberry Pi をセットアップする](%5B102%5D-Raspberry-Pi-%E3%82%92%E3%82%BB%E3%83%83%E3%83%88%E3%82%A2%E3%83%83%E3%83%97%E3%81%99%E3%82%8B)

## 必要なもの
Raspberry Pi 以外に必要となるものは以下となります

- SORACOM Air SIM
- LTE USB モデム MKI MN12A

## SIM のサイズを変換する
![](img/104/sim1.jpg)
Air SIMを取り外します。Air SIMの端子を触らないように気をつけます。

![](img/104/sim2.jpg)
SIM変換アダプタは、真ん中の nano サイズ → 標準サイズ変換を使います。

![](img/104/sim3.jpg)
SIM カードを切り欠きにあわせてアダプタにはめると、このような形となります。

## SIM を モデムに入れる
以下の要領で、SIM カードをモデムに入れます。

![](img/104/MKI.png)

## PC でモデムの設定を行う
![モデム設定画面1](img/104/modem-01.png)
PC にモデムを接続し、 http://192.168.1.1 のアドレスにアクセスし、ユーザ名・パスワード admin/admin でログインします。

![モデム設定画面2](img/104/modem-02.png)
クイックセットアップを選択します。

![モデム設定画面3](img/104/modem-03.png)
ユーザ設定はそのままでよいでしょう。

![モデム設定画面4](img/104/modem-04.png)
インターネット接続設定画面では、APN自動設定のチェックを外し、"APN 設定"の文字をクリックします。

![モデム設定画面5](img/104/modem-05.png)
LTE APN に、soracom.io と指定します。

![モデム設定画面5](img/104/modem-06.png)
APN自動設定のチェックが外れている事を確認して、次へをクリックします。

![モデム設定画面6](img/104/modem-07.png)
最後は、完了を押すだけで、設定完了です。

![モデム設定画面7](img/104/modem-08.png)
このように表示されていれば、接続が出来ています。

## Raspberry Pi に接続する
![](img/104/raspi.jpg)
Raspberry Pi に LTE モデムを接続します。

Raspberry Pi に SSH でログインして、以下のコマンドを実行し、LTE 接続が出来ているかを確認します。

Google Public DNS (8.8.8.8) への到達性を ping コマンドで調べます。  
また、ifconfig.io というサイトにアクセスして、インターネットへ接続する際の IP アドレスを調べます。

### コマンド
```
ping 8.8.8.8
(Ctrl+C で止める)
curl ifconfig.io
host $(curl -s ifconfig.io)
```

### 実行結果
```
pi@raspberrypi:~ $ ping 8.8.8.8
PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.
64 bytes from 8.8.8.8: icmp_seq=1 ttl=55 time=343 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=55 time=342 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=55 time=361 ms
64 bytes from 8.8.8.8: icmp_seq=4 ttl=55 time=340 ms
^C
--- 8.8.8.8 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3002ms
rtt min/avg/max/mdev = 340.908/347.329/361.814/8.434 ms
pi@raspberrypi:~ $ curl ifconfig.io
xxx.xxx.xxx.xxx
pi@raspberrypi:~ $ host $(curl -s ifconfig.io)
xxx.xxx.xxx.xxx.in-addr.arpa domain name pointer ec2-xxx-xxx-xxx-xxx.ap-northeast-1.compute.amazonaws.com.
```

SORACOM プラットフォームは AWS(Amazon Web Services)クラウド 上で稼働しているため、外部サイトから見ると AWS からのアクセスに見えることが確認出来ました。

## まとめ
これで Raspberry Pi が SORACOM Air SIM を使ってクラウドに接続され、インターネットへ接続出来たことを確認できました。

以上で、本章は完了となります。
