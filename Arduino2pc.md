# ２：ArduinoIDEをインストールしてノートPCと接続

## ダウンロード

[Arduino-IDEをダウンロード](https://www.arduino.cc/en/Main/Software)します。

## Arduino UNO と PC の接続

Windows10, Mac OS X (10.12)では、Arduino UNO をUSBケーブルで接続すると認識されます。

Windows7,8はArduino UNOを接続した際にドライバーのインストールが求められます。ダウンロードして解凍したフォルダの中の「Drivers」というフォルダよりドライバをインストールして下さい。
Macで古いOSを使用している場合は接続しても認識されない場合があります。この場合は[FTDIのドライバをインストール](http://www.ftdichip.com/Drivers/VCP.htm)が必要になります。

## Mac OS X Sierra で OSがハングアップ

Arduino を MacBook Pro に繋いでいきなりハングアップしてしまいましたので記事を追加します。解決方法は以下URLの記載通り。

http://www.mblock.cc/docs/run-makeblock-ch340-ch341-on-mac-os-sierra/

ターミナルアプリを起動して以下コマンドを実行します。
```
sudo rm -rf /System/Library/Extensions/usb.kext
sudo rm -rf /Library/Extensions/usbserial.kext
```

CH340のドライバをダウンロードしてインストールし、再起動します。

http://download.makeblock.com/mblock/CH34x_Install_V1.3.pkg

また、こちらのドライバも有効な様です。（試してません）

https://tzapu.com/ch340-ch341-serial-adapters-macos-sierra/

## Arduino IDEを起動

Windowsは展開したフォルダのarduino.exeをダブルクリックして下さい。
Macはアプリケーションフォルダに移動したArduino IDEのアイコンをダブルクリックして下さい。

詳しくは、以下スイッチサイエンスのリンクの説明を参考にします。

http://trac.switch-science.com/wiki/Arduino

## プログラムのコンパイルとアップロード

以下、URLからプログラムをダウンロードして解凍し、smartcar_1602aフォルダの、smartcar_1602a.inoを Arduino IDE でコンパイルし、Arduinoへアップロードします。

https://github.com/bluemooninc/smartcar