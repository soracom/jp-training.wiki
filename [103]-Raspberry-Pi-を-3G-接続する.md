# [103] Raspberry Pi を 3G 接続する
ここでは、Raspberry Pi を SORACOM Air SIM と USB モデムを使用して、3G 接続します。

## 前提条件
以下を完了し、SORACOM アカウントの作成と、Raspberry Pi への SSH 接続が出来ていること

- [101 SORACOM アカウント作成](%5B101%5D-SORACOM-%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E4%BD%9C%E6%88%90)
- [102 Raspberry Pi をセットアップする](%5B102%5D-Raspberry-Pi-%E3%82%92%E3%82%BB%E3%83%83%E3%83%88%E3%82%A2%E3%83%83%E3%83%97%E3%81%99%E3%82%8B)

## 必要なもの
Raspberry Pi 以外に必要となるものは以下となります

- SORACOM Air SIM
- 3G USB モデム Abit AK-020

## SIM のサイズを変換する
Air SIMを取り外します。Air SIMの端子を触らないように気をつけます。

![](img/103/sim1.jpg)

SIM変換アダプタは、真ん中の nano サイズ → 標準サイズ変換を使います。

![](img/103/sim2.jpg)

SIM カードを切り欠きにあわせてアダプタにはめると、このような形となります。

![](img/103/sim3.jpg)

## SIM を モデムに入れて Raspberry Pi に接続する
以下の要領で、SIM カードをモデムに入れ、Raspberry Pi に接続します。

![](img/103/AK-020.png)

## Raspberry Pi で接続設定を行う
