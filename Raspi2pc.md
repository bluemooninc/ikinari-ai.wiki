Raspi2pc

# 1:RaspberryPiとノートPCをローカル接続

## DHCPサーバの設定

Macの場合は「システム設定>>ネットワーク>>DHCPサーバを使用」の順に設定します。
Windowsの場合は、[Open DHCP Server](https://ja.osdn.net/projects/sfnet_dhcpserver/)をインストールして有効にします。

### Windows 7/8/10

ローカルネットワーク の EtherNet のプロパティにて IPv4 の設定をDHCP取得より固定に変更します。
IPアドレス　192.168.1.100
サブネットマスク　255.255.255.0
デフォルトゲートウェイ　192.168.1.1

OpenDHCPServerのフォルダに移動して OpenDHCPServer.ini を編集します。

```
[LISTEN_ON]
#リスンアドレス＝指定しない(自分)

[LOGGING]
#ログ出力レベル＝なし
LogLevel=None

[REPLICATION_SERVERS]
#ネットワーク内のOpenDHCPServer間での同期設定＝しない。

[HTTP_INTERFACE]
#WEB用ステータス表示＝指定しない＝デフォルトで6789ポート

#８件までクライアントの制限ができる＝指定しない
;HTTPClient=192.168.0.11
;HTTPClient=192.168.23.123

#WEBステータスのタイトル＝指定しない
;HTTPTitle=This is Custom Title

[RANGE_SET]
#DHCPのリリース範囲
DHCPRange=192.168.1.20-192.168.1.99


[GLOBAL_OPTIONS]
#ルータのDHCPを無効にしてここを有効にする
DomainServer=192.168.1.100
Router=192.168.100.1
```

## 接続

RaspberryPi(以後RPi)とNotePCをLanケーブルで接続しUSB電源を接続。arpコマンドで、Raspberry PiのIPアドレスを調査します。

```
mbp15:dev bluemooninc$ arp -a
? (192.168.2.17) at b8:27:eb:3:a4:53 on bridge100 ifscope [bridge]
```

IPアドレスとMACアドレスの一覧が出るかと思います。Raspberry PiのMACアドレスはベンダーID(b8:27:eb) + CPUシリアル番号の下6桁、と決っています。一覧表示されたリストの中で[b8:27:eb]で始まるMACアドレスのIPがRaspberry PiのIPとなります。
