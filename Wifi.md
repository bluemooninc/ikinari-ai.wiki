# Wi-Fi 設定

まず、Wi-Fiアダプタが利用可能か調べます。
```
>ip addr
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
