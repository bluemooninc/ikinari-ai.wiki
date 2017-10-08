# RaspberryPiのコマンドをArduinoで受け取ってモータを駆動

Arduino IDEのデバッグウィンドウを開いて待機・Raspberry Pi に SSHで入って

```
>cd ikinari-ai
>python i2c.py       ## モーター駆動開始
>python i2c.py stop  ## モーター駆動停止
```

## i2c デバイスの確認

まずは、正しく結線されているかジャンパーピンを確認します。
以下、i2cdetect というコマンドを使うと、Raspberry Pi 常に接続されたデバイスが認識されている事を確認できます。

lcd.py では 0x3f に 1602Aディスプレイデバイス を設定してコマンドを送出しています。
また、i2c.py では 0x04 に Arduino を設定して送出しています。

```
pi@raspberrypi:~/$ i2cdetect -y 1
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:          -- 04 -- -- -- -- -- -- -- -- -- -- --
10: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
20: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
30: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 3f
40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
50: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
60: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
70: -- -- -- -- -- -- -- --
```

## i2cset コマンドを使う

i2cset をコマンドラインから実行して、i2cデバイスに送信・受信を行うことができます。
i2cset で Arduino のsurvoモーターを駆動されてみましょう。
```
## Arduino(0X04)に[9]を送信する
i2cset -y 1 0x04 0x00 0x09
## Arduino(0X04)に[12]を送信する
i2cset -y 1 0x04 0x00 0x0c
## Arduino(0X04)に[15]を送信する
i2cset -y 1 0x04 0x00 0x0f

```

## python でコマンドを送る

smbus ライブラリを使用して、Arduinoにコマンドを送りArduinoからデータを取得するサンプルを実行してみます。

(test_i2c.py)
```
import threading
import smbus
import time

I2C_ADDRESS = 0x04    ## Arduino Slave Device ADDRESS
bus = smbus.SMBus(1)  ## Use Raspberry Pi SMBus
WAIT_TIME = 0.2       ## Time to sleep between the signale

def loop():
    ## Send Byte Data as a command
    bus.write_byte(I2C_ADDRESS, 0xFF)
    ## Time constant
    time.sleep(WAIT_TIME)
    ## Send Request for get data from Arduino
    value=bus.read_byte(I2C_ADDRESS)
    print "Return: "+str(value)
    t=threading.Timer(WAIT_TIME, loop)
    t.start()

t=threading.Thread(target=loop)
t.start()
```

WAIT_TIME はシグナルをやりとりする間隔で、短いほど沢山処理できますが途中で処理が被ると エラーが発生します。エラーが出ないように間隔をとるとベストタイイングの秒数が計測できます。

```
IOError: [Errno 5] Input/output error
```

```
import i2c
## コマンドを送る
i2c.move_survo(9)
## ステータスを得る
ret = i2c.get_status()
print ret
```