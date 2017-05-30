#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time, requests, json, hcsr04

# 第一引数でインターバル秒数を指定可能(デフォルト６秒)
interval=5 if len(sys.argv)==1 else int(sys.argv[1])

# 止めるまでループ
while True:
    start_time = time.time()
    print "- 距離を測定 "
    distance = hcsr04.read_distance()
    if distance:
        print "距離: %.1f cm" % (distance)
        headers = {'Content-Type': 'application/json'}
        payload = {'distance': round(distance*10)/10 }
        print "- Harvest にデータ送信中"
        try:
            r = requests.post('http://harvest.soracom.io', data=json.dumps(payload), headers=headers, timeout=5)
            print r
        except requests.exceptions.ConnectTimeout:
            print 'ERROR: コネクションタイムアウト - 3G接続を確認して下さい'
            sys.exit(1)
        if r.status_code == 400:
            print 'ERROR: データを送信出来ませんでした - Harvest を有効にしているか確認して下さい'
            sys.exit(1)
        print

    # 次のループまでの間スリープ
    wait = start_time + interval - time.time()
    if wait > 0:
        time.sleep(wait)
