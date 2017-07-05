Raspi2pc

# 1:RaspberryPiとノートPCをローカル接続

## DHCPサーバの設定

ノートパソコンに　DHCPサービスを組み込むと Raspberry Pi を LANケーブルで直結しダイレクトにコンソールログインする事ができます。

Macの場合は「システム設定>>ネットワーク>>DHCPサーバを使用」の順に設定します。Ubuntu な方は良しなに・・・。

しかし、Windowsの場合は OpenDHCP Server や DHCP server for Windows がありますが、Windows10の最新環境で試したところ上手く行きませんでした。Windowsクライアントにはサーバ系サービスが組み込みにくい傾向にあるので本講座では致し方なく諦め、ルーターやWiFiから提供される DHCP サービスを利用して進めます。

## ダイレクト接続

ダイレクト接続の場合、RaspberryPi(以後RPi)とNotePCをLanケーブルで接続しUSB電源を接続。arpコマンドで、Raspberry PiのIPアドレスを調査します。

```
mbp15:dev bluemooninc$ arp -a
? (192.168.2.17) at b8:27:eb:3:a4:53 on bridge100 ifscope [bridge]
```

IPアドレスとMACアドレスの一覧が出るかと思います。Raspberry PiのMACアドレスはベンダーID(b8:27:eb) + CPUシリアル番号の下6桁、と決っています。一覧表示されたリストの中で[b8:27:eb]で始まるMACアドレスのIPがRaspberry PiのIPとなります。

## Lanケーブル接続

LANケーブルでハブやルータに接続した場合は、HDMIケーブルをディスプレイに接続して起動画面より IP アドレスを確認します。本講座の SDカードを持っている場合組み上げたロボットの LCD ディスプレイに IPアドレスが表示されるのを待ちます。

## Wifi接続

USBにWiFiドングル接続
