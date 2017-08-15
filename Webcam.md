# USBカメラをRaspberryPiに繋いで画像取得

Raspberry Pi に SSH でログインし、WebCamの接続を確認して撮ってみます。

USBデバイスとしてWebCamが接続されているか確認表示する。

```
>lsusb
Bus 001 Device 004: ID 058f:5608 Alcor Micro Corp.
```

次に、写真を撮ってみます。

```
>cd
>sudo fswebcam tmp.jpg
>ls -al
```

撮った写真を確認してみましょう。
以下ターミナルコマンドで Mac や Windows のRaspberry Pi からファイルを取得してパソコンで見てみます。
もしくはSFTPでダウンロードしても良いです。

```
scp pi@192.168.2.18:~/tmp.jpg .  ## PCで確認
```

## Trouble Shooting

lsusb で認識されているのに以下 time out メッセージとなる事がありました。
```
--- Capturing frame...
Timed out waiting for frame!
No frames captured.
```

この場合、 uvcvideo モジュールを削除して再度設定すると成功します。
```
pi@raspberrypi:~$ sudo rmmod uvcvideo
pi@raspberrypi:~$ sudo modprobe uvcvideo nodrop=1 timeout=5000 quirks=0x80
```

lsusb で認識しているのにキャプチャー実行でデバイス認識しない。これは、電圧不足です。RaspberryPiは外部へのUSB給電が弱いので、モバイルバッテリーからGPIOのVOL,GNDにダイレクト給電するとより多くの電圧が流れます。

```
--- Capturing frame...
VIDIOC_DQBUF: No such device
No frames captured.
```