# Wi-Fi 設定

PC と Raspberry Pi をLANケーブルで直結した場合、 Raspberry Pi の IP アドレスを確認します。(PC側には事前にDHCPサービスの実行が必要）
HDMIディスプレイとUSBキーボードで接続している場合は、ログインして次項より先の解説に進みます。

```
$ arp -a
? (192.168.0.1) at 0:10:18:de:ad:5 on en0 ifscope [ethernet]
? (192.168.2.19) at b8:27:eb:7d:59:bb on bridge100 ifscope [bridge]
? (224.0.0.251) at 1:0:5e:0:0:fb on en0 ifscope permanent [ethernet]
? (239.255.255.250) at 1:0:5e:7f:ff:fa on en0 ifscope permanent [ethernet]
```
b8:27 で始まるMACアドレスが Raspberry Pi の印です。ですので上記なら 192.168.2.19 がIPアドレス。
次にログインします。

```
$ ssh pi@192.168.2.19
The authenticity of host '192.168.2.19 (192.168.2.19)' can't be established.
ECDSA key fingerprint is SHA256:Voz+RdajbDN6OqnP137eZDn6HpJLARPFt8bUiwRQ0IE.
Are you sure you want to continue connecting (yes/no)? yes ## <= (yesを入力します）
Warning: Permanently added '192.168.2.19' (ECDSA) to the list of known hosts.
pi@192.168.2.19's password: <= (パスワード入力を求められますので、自分で変更していないなら raspberry です。
```

ログイン出来たら、以下コマンドで Wi-Fiアダプタが利用可能か調べます。

```
>ip addr
(-省略-)
3: wlan0: <NO-CARRIER,BROADCAST,MULTICAST,UP> mtu 1500 qdisc mq state DOWN group default qlen 1000
    link/ether 00:0f:00:2e:62:db brd ff:ff:ff:ff:ff:ff
```
wlan0: という記載のある行がWiFi

自分のWi-Fi環境に合わせて SSID PASS を書き換えて、設定ファイルに出力します。

```
sudo sh -c 'wpa_passphrase SSID PASS >> /etc/wpa_supplicant/wpa_supplicant.conf’
```

設定した内容は以下の様に確認できます。

```
$sudo cat /etc/wpa_supplicant/wpa_supplicant.conf
country=GB
ctrl_interface=DIR=/var/run/wpa_supplicant GROUP=netdev
update_config=1
network={
    ssid="hoge-fuga"
    #psk="xxxxxx"
    psk=eca950...
}
```

設定したら Shutdown して LANケーブルを抜き、起動後、自動でWiFiによるネットワーク設定がされるか確認します。HDMI入力のディスプレイがある場合は繋いだ方がわかりやすいです。ない場合はLCDが自動で通知されるのを待ちます。
Shutdown は以下コマンドです。コマンドを打った後、緑のランプが数回点滅して消灯するまで３０秒ほど待ちます。緑のランプが点灯しなくなったらUSBケーブルとLANケーブルを Raspberry Pi から抜いて３秒位かぞえて再び入れると再起動します。
```
$ sudo shutdown now
```
HDMI ケーブルでディスプレイに繋ぐと、IPアドレスが表示されます。もしくは教材のボタンをワンプッシュすると、LCDに日付とIPアドレスが表示されます。

![wifihdmi](https://user-images.githubusercontent.com/1677443/27697289-c048feec-5d2e-11e7-8fe6-8c23e956dbf3.jpg)

![ipaddress](https://user-images.githubusercontent.com/1677443/27697697-f861d226-5d2f-11e7-9f64-07a4615615f6.jpg)

