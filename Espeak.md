# 画像分類テキスト出力を音声に変換再生

Raspberry Pi の 画像出力フォルダに TensorFlow で解析した結果のテキストが出力されています。
これを、 espeak という音声合成出力のプログラムでアナログ音声出力します。

```
>cd ikinari-ai
>python espeak.py
```
このプログラムは、 /home/pi/ikinari-ai/static/img/*.jpg.txt のファイルで最新の解析結果を音声合成で喋ります。

以下は、Ubuntu等のPCで行う時のインストール例です。

```
sudo apt-get install espeak
espeak -ven+m3 -k5 -s150 "Testing 1,2,3"
espeak -ven+f3 -k5 -s150 "Testing 1,2,3"  // for female voice
```