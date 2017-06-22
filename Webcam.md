# USBカメラをRaspberryPiに繋いで画像取得

Linux【lsusb】USBデバイスを表示する

```
>lsusb
Bus 001 Device 004: ID 058f:5608 Alcor Micro Corp.
```

写真を撮ってみます。

```
>cd
>sudo fswebcam tmp.jpg
>ls -al
```

MacやWindowsのターミナルコマンドでRaspberry Pi からファイルを取得してパソコンで見てみます。もしくはSFTPでダウンロードしても良いです。

```
scp pi@192.168.2.18:~/tmp.jpg .  ## PCで確認
```

