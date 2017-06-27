# 一連の動きをCRON化して3分毎実行

教材の Raspberry Pi にはすでにロボットを動かして写真を撮り内容を解析してテキストを読み上げる為のシェルコマンドが設定されています。
このシェルコマンド１つでウェブカメラから1ファイルの画像をキャプチャーしてTensorFlowの画像解析で分類し、その結果のテキストをファイル保存して、音声合成プログラムでそのテキストファイルの中身を読み上げます。

Raspberry Pi に SSH 接続して確認してみましょう。

```
>crontab -e
*/3 * * * * /home/pi/ikinari-ai/capture.sh
```

capture.sh の内容
```
#!/bin/bash
## capture WebCam から画像取得
cd /home/pi/ikinari-ai
sudo /home/pi/.anyenv/envs/pyenv/shims/python lcd.py Run TensorFlow
sudo /usr/bin/fswebcam /home/pi/ikinari-ai/tmp.jpg

## Resize and CNN リサイズして画像分類
sudo /home/pi/.anyenv/envs/pyenv/shims/python lcd.py
/home/pi/.anyenv/envs/pyenv/shims/python moveresize.py
/home/pi/.anyenv/envs/pyenv/shims/python xception.py

## Speak to TensorFlow responce 画像分類結果を読み上げ
/home/pi/.anyenv/envs/pyenv/shims/python espeak.py

## Send GO command to Arduino ロボットを移動
/home/pi/.anyenv/envs/pyenv/shims/python i2c.py
```
