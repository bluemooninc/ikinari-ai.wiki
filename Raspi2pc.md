Raspi2pc

# 1:RaspberryPiとノートPCをローカル接続

## DHCPサーバの設定

Macの場合は「システム設定>>ネットワーク>>DHCPサーバを使用」の順に設定します。
Windowsの場合は、[Open DHCP Server](https://ja.osdn.net/projects/sfnet_dhcpserver/)をインストールして有効にします。

## 接続

RaspberryPi(以後RPi)とNotePCをLanケーブルで接続しUSB電源を接続。arpコマンドで、Raspberry PiのIPアドレスを調査します。

```
mbp15:dev bluemooninc$ arp -a
? (192.168.2.17) at b8:27:eb:3:a4:53 on bridge100 ifscope [bridge]
```

IPアドレスとMACアドレスの一覧が出るかと思います。Raspberry PiのMACアドレスはベンダーID(b8:27:eb) + CPUシリアル番号の下6桁、と決っています。一覧表示されたリストの中で[b8:27:eb]で始まるMACアドレスのIPがRaspberry PiのIPとなります。
