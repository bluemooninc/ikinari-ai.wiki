# 一連の動きをCRON化して3分毎実行

教材の Raspberry Pi にはすでにロボットを動かして写真を撮り内容を解析してテキストを読み上げる為のシェルコマンドが設定されています。

Raspberry Pi に SSH 接続して確認してみましょう。

```
>crontab -e
*/3 * * * * /home/pi/ikinari-ai/capture.sh
```


