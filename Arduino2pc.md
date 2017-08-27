# ２：ArduinoIDEをインストールしてノートPCと接続

## ダウンロード

[Arduino-IDEをダウンロード](https://www.arduino.cc/en/Main/Software)します。

## Arduino UNO と PC の接続

![arduino2pc](https://user-images.githubusercontent.com/1677443/27968548-637bdb94-6382-11e7-87d2-8ec7c321dba8.jpg)

## Windows の場合

ダウンロードしたファイルをすべて展開を選びCドライブのルートへ解凍します。そのフォルダの中にある arduino.exe をピンでとめればショートカットに登録できます。

ドライバは、Arduino IDE を解凍したフォルダ「Drivers」というフォルダが存在するのでこちらよりドライバをインストールして下さい。インストール方法は以下を参考にします。

https://startingelectronics.org/software/arduino/installing-arduino-software-windows-10/

## FTDI ドライバーについて

Arduinoはパソコンとの通信に、USBシリアル変換器(USBシリアルアダプタ)を使用しています。そしてUSBシリアル変換に使われるICに、FTDI社のICを用いているのでこのドライバーが必要となります。最近では Mac/Windows 共に OS Update でインストールされますが、必要に応じてドライバをインストールする必要があります。

## Mac OS X の場合

Macで接続しても認識されない場合、CH340のドライバをダウンロードしてインストールし、再起動します。

http://download.makeblock.com/mblock/CH34x_Install_V1.3.pkg

こちらFTDI社のオリジナル・ドライバです。（参考用）
[FTDIのドライバをインストール](http://www.ftdichip.com/Drivers/VCP.htm)

### Sierra で OSがハングアップ

Arduino を MacBook Pro に繋いでいきなりハングアップしてしまいましたので記事を追加します。解決方法は以下URLの記載通り。

http://www.mblock.cc/docs/run-makeblock-ch340-ch341-on-mac-os-sierra/

ターミナルアプリを起動して以下コマンドを実行します。
```
sudo rm -rf /System/Library/Extensions/usb.kext
sudo rm -rf /Library/Extensions/usbserial.kext
```
また、こちらのドライバも有効な様です。（試してません）

https://tzapu.com/ch340-ch341-serial-adapters-macos-sierra/

再起動後に Arduino をUSBポートに接続して、 ls -l /dev/tty.* をコマンドライン実行します。
tty.wchusbserial1410 が表示されれば、認識成功です。

```
mbp15:~ bluemooninc$ ls -l /dev/tty.*
crw-rw-rw-  1 root  wheel   19,   0  7  8 01:36 /dev/tty.Bluetooth-Incoming-Port
crw-rw-rw-  1 root  wheel   19,   2  7  8 01:39 /dev/tty.wchusbserial1410
```

## Arduino IDEを起動

Windowsは展開したフォルダのarduino.exeをダブルクリックして下さい。
Macはアプリケーションフォルダに移動したArduino IDEのアイコンをダブルクリックして下さい。

Tools > Port より、USBシリアル接続を選択します。

詳しくは、以下スイッチサイエンスのリンクの説明を参考にします。

http://trac.switch-science.com/wiki/Arduino

## プログラムのコンパイルとアップロード

以下、URLからプログラムをダウンロードして解凍します。

https://github.com/bluemooninc/smartcar

![smartcar_download](https://user-images.githubusercontent.com/1677443/27968828-99df83e2-6383-11e7-825c-9fc1edf17bd2.jpg)

Arduino IDE の sketch > include library > Add zip library > で smartcar/library/フォルダの中から NewPing.zip を選択します。

Arduino IDE の File Open で　smartcar_1602a フォルダの中から smartcar_1602a.ino を選択します。
Arduino IDE でコンパイルし、Arduinoへアップロードします。

![compile](https://user-images.githubusercontent.com/1677443/27968709-172e9cb2-6383-11e7-8dbb-16b52d8eb901.jpg)
