Raspi2pc

# 1:RaspberryPiとノートPCをローカル接続

## Wifi接続

Raspberry Pi に SSH 接続するもっとも簡便な方法です。Raspberry Pi 2B の初期設定には、HDMIディスプレイとUSBキーボードとUSB-WiFiドングルが必要です。設定方法は[別ページ](https://github.com/bluemooninc/ikinari-ai/wiki/Wifi)を参照ください。

Raspberry Pi の USBインターフェース に WiFi ドングルを接続してそのIPアドレスに SSH で接続します。講習会では今後こちらをメインに行なっていきます。理由は、有線LANではハブを用意し敷設する準備が必要ですし、ダイレクト接続はWindows環境では厳しい傾向にあるためです。

講習会の会場では、講師の MacBook から WiFi 環境に接続し、その MacBook より DHCPサービスを提供し、 AirMac Extreme をルーター+DHCPモードで内部LANを提供します。会場では、参加者は AirMac Extreme に設定した SSID,Password に接続して Raspberry Pi に SSH ログインします。この環境により、１つの AirMac Extreme で最大25台の Raspberry Pi と参加者のパソコン接続が可能となります。さらに人数が多い場合はブリッジモードにした AirMac Extreme を 25人 x 台数で設営します。

## ダイレクト接続

ノートパソコンに　DHCPサービスを組み込むと Raspberry Pi を LANケーブルで直結しダイレクトにコンソールログインする事ができます。

Macの場合は「システム設定>>ネットワーク>>DHCPサーバを使用」の順に設定します。Ubuntuにはisc-dhcp-serverが良いです。Windowsの場合は OpenDHCP Server や DHCP server for Windows がありますが、Windows10の最新環境で試したところ上手く行きませんでした。Windowsクライアントにサーバ系サービスは組み込みにくいので、ルーターやWiFiから提供される DHCP サービスを利用する事をお勧めします。

ダイレクト接続の場合、RaspberryPi(以後RPi)とNotePCをLanケーブルで接続しUSB電源を接続。arpコマンドで、Raspberry PiのIPアドレスを調査します。

```
mbp15:dev bluemooninc$ arp -a
? (192.168.2.17) at b8:27:eb:3:a4:53 on bridge100 ifscope [bridge]
```

IPアドレスとMACアドレスの一覧が出るかと思います。Raspberry PiのMACアドレスはベンダーID(b8:27:eb) + CPUシリアル番号の下6桁、と決っています。一覧表示されたリストの中で[b8:27:eb]で始まるMACアドレスのIPがRaspberry PiのIPとなります。

## Lanケーブル接続

LANケーブルでハブやルータに接続した場合は、HDMIケーブルをディスプレイに接続して起動画面より IP アドレスを確認します。本講座の SDカードを持っている場合組み上げたロボットの LCD ディスプレイに IPアドレスが表示されるのを待ちます。
