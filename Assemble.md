## LCD と Raspberry Pi の接続

LCD は 1602A という型番の LCD を i2C シリアル通信で Raspberry Pi と接続します。PIN配列の2（V）,3(SDA),5(SCL),9(G)を使用します。
SDAはシリアルデータで、SCLはシリアルクロックを意味します。

![raspberry_gpio-pins_b_plus](https://user-images.githubusercontent.com/1677443/27714719-ba543986-5d6d-11e7-918b-3107a5e6bb98.jpg)

1602A側はボードに書いてある４ピンをそれぞれ接続します。写真では、上から G,V,SDA,SCLです。

![1602raspi](https://user-images.githubusercontent.com/1677443/27650292-68aaeda4-5c6f-11e7-98df-84c9107069fd.jpg)

## Arduino と L298N を接続

まず、回路図の仕様を理解します。
https://analogicintelligence.blogspot.jp/2016/09/l298n-dual-h-bridge-motor-controller.html

外部電源に5V〜12Vのモーター駆動。回路電源に5Vの合わせて２系統の電力が必要です。12V側には100円均一等で手に入る単三乾電池２本で500mAの出力のあるUSBモバイルバッテリーから+,-を接合します。5V側はArduinoSensor Shield V5.0 のVCC,GNDを接続します。

![l298n](https://user-images.githubusercontent.com/1677443/29832828-70c4a92c-8d24-11e7-8ff1-57343227d09c.jpg)

回路制御は Arduino と モータードライバをジャンパー接続します。Digital I/O の2,3,4,5 をL298Nの1,2,3,4に接続します。

![shieldv5](https://user-images.githubusercontent.com/1677443/27715094-d764dd6c-5d6f-11e7-9e71-79e0317ad9d4.jpg)

モータードライバ側は写真の右から1,2,3,4となります。それぞれデジタル信号を受け取ると以下の処理が実行されます。
IN1 - OUT1側が正極、OUT2側が負極になる
IN2 - OUT1側が負極、OUT2側が正極になる
IN3 - OUT3側が正極、OUT4側が負極になる
IN4 - OUT3側が負極、OUT4側が正極になる



## 1602A と Arduino を接続

Raspberry Pi から 1602A まで接続したら、三又のケーブルを Arduino まで接続します。 Arduino 側の Sensor Shield V5 のシリアル入力 A5 に SCL A4 に SDA を接続します。 VCCをArduinoに接続するとモーターがうまく動く場合や逆にRaspberryPiが動かない場合もあるので調整しながら接続するかしないか決めます。GND は A5 のGポートへ接続します。

![arduino1602a](https://user-images.githubusercontent.com/1677443/27743298-788ed4fa-5df6-11e7-88ff-6564ace92fca.jpg)

## HC-SR04 と Arduino との接続

超音波センサー(HC-SR04)と Arduino を接続します。この超音波センサーは非接触で2～400cmの距離を3mmの精度で測距する事が出来ます。

![arduinohc](https://user-images.githubusercontent.com/1677443/27744516-b79dac8a-5dfa-11e7-9342-41d88426d89c.jpg)

## SG90 と Arduino との接続

サーボモーター(SG90)と Arduino を接続します。サーボモーターは回転数や回転角度を指定して制御するモーターです。SG90は約5Vで駆動し、0.1秒で60度軸が回転するスペックです。Arduinoからは、PWM(Plus Width Modulation：パルス幅変調)出力を使用して制御します。PWMは、矩形波の周波数を 0 - 255 の段階で出力する事が出来、SG90はこのパルス波の周波数に従って角度を変更します。

![arduinosg90](https://user-images.githubusercontent.com/1677443/27746511-71475b52-5e02-11e7-8531-faf1dacca586.jpg)

## PAM8403 と L298N と Arduino の電源接続

PAM8403 は、 5V 電力入力で 3W 2CH 出力のDクラス・オーディオアンプのボードで、この電源供給を Arduino の Sensor Shield V5 から取ります。L298N は前述のモータードライブですがこれも同様に Arduino の Sensor Shield V5 から取ります。そのために、まず二又に電源ケーブルを作りそれを Sensor Shield V5 のパワーブロックに接続します。

（Dクラスはオーディオ信号をパルス化して増幅するデジタル方式の事を示します。）

![amp](https://user-images.githubusercontent.com/1677443/27746955-3cf87b18-5e04-11e7-95ee-d91e462c1473.jpg)

![amparduino](https://user-images.githubusercontent.com/1677443/27747448-1cf23c76-5e06-11e7-8b84-95686e53baec.jpg)

## DCモーターとの接続

左側端子台は左のDCモーターの端子と接続し電流の方向は、IN1、IN2の入力内容により、正・逆となります。
OUT1・OUT2にDCモーターを接続します。

右側端子台は右のDCモーターの端子と接続し電流の方向は、IN3、IN4の入力内容により、正・逆となります。
OUT3・OUT4にDCモーターを接続します。

![motor298n](https://user-images.githubusercontent.com/1677443/27748212-857e600a-5e09-11e7-89e4-bcc498bd0939.jpg)

## ヘッドマウントの組み立て

USBウェブカメラに、超音波センサー(HS-SR04)、LCDディスプレイ(1602A)を盛り付けて針金で止めます。

![headmount](https://user-images.githubusercontent.com/1677443/27748411-550c6fa6-5e0a-11e7-9f18-f4c46781aff9.jpg)

## USB 電源周りの接続

Raspberry Pi 側に WebCam, WiFi を接続して、大容量リチウムイオンバッテリー（同時出力3.0A以上）を Arduino, Raspberry Pi の電源接続します。ikinari-ai 講習用のSDカードが Raspberry Pi にセットされていれば、電源ONでOSが立ち上がり、画面キャプチャー、画像解析、音声合成出力、Arduino制御の一連のプログラム自動実行されます。

![usbpower](https://user-images.githubusercontent.com/1677443/27749110-1a40798c-5e0d-11e7-9528-b25e5dbe28c1.jpg)

## Arduino と Raspberry Pi を固定

１：ストローを３Cmの長さに４本切り、Arduinoの４つの穴にねじ込みます。

![3cmstrow](https://user-images.githubusercontent.com/1677443/27649925-3d2c9868-5c6e-11e7-9827-43c23d2c1ad5.jpg)

２：４つの足が水平になる様に長さを調整し、はみ出た分はハサミでカットします。

![arduino3cm](https://user-images.githubusercontent.com/1677443/27649793-cb9e3f62-5c6d-11e7-8631-859e557cb031.jpg)

３：グルーガンを温めて４本のストローの芯の中に流し込み少し溢れた状態にしてRaspberryPiに密着させます。この時、ストローの半円がRaspberryPiに乗る状態がちょうど良いです。

![足の接着](https://user-images.githubusercontent.com/1677443/27603531-55e3b2dc-5bb1-11e7-8958-a417e9291367.jpg)

４：Arduino側もグルーガンでストローの頭に盛り上げて蓋をします。冷えて固まるまで押し付けます。完全に接着出来たら動かしてもゆらゆらしない事を確認します。失敗したらグルーを手で剥がして再度接着した方が綺麗に付きます。

## モータードライバーと RaspberryPiの固定

L298Nという名称のモータードライバーを RaspberryPi に接合します。正式名称は、 L298N Dual H-Bridge Motor Controller module です。２つのDCモーターをコントロールします。Arduinoからは 5v VCC と GND に接続します。写真はミスで12V側に接続してますが動く個体と動かない個体があります。特徴としては5Vに繋がないと電圧不足でLEDが点灯しません。

![L298N](https://user-images.githubusercontent.com/1677443/27649424-af257f86-5c6c-11e7-86e6-1140092cafb3.jpg)

## モータードライバーと Arduinoの固定

表に返して今度は Arduino と接合します。

![l298arduino](https://user-images.githubusercontent.com/1677443/27649619-3f3df616-5c6d-11e7-97f7-a2a1f7aa2d52.jpg)
