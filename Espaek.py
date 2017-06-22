# 画像分類の結果をテキスト出力、音声に変換再生

イメージフォルダにある最新のテキストファイルを読み込んで、その内容を音声出力します。

```
>cd ~/ikinari-ai
>python espeak.py
```

Ubuntu や Debian でインストールして音声出力をテストする方法は以下です。

```
sudo apt-get install espeak
espeak -ven+m3 -k5 -s150 "Testing 1,2,3"
espeak -ven+f3 -k5 -s150 "Testing 1,2,3"  // for female voice
```
