# リサイズ画像の画像分類をTensorFlowで解析実行

リサイズされた画像データを読み込んで分類器に掛けます。
教材中のロジックは xception を使用しています。

参考URL http://tensorflow.classcat.com/2017/05/15/tensorflow-cnn-model-comparison/

ResNet, Inception, xception 

以下のプログラムで分類が行われ結果のテキストがブラウジング用のイメージフォルダに出力されます。
出力されるファイルは /home/pi/ikinari-ai/static/img/ です。

```
>cd ~/ikinari-ai
>python xception.py
```

実行すると以下の様な出力が出ます。

```
Input image shape: (1, 224, 224, 3)
845
Predicted: [[('n04376876', 'syringe', 0.68175328)]]
```

Input image shape:の出力内容の意味は、 (1, 224, 224, 3)⇒(画像の枚数、画像の縦の長さ、画像の横の長さ、チャネル数(RGB))
845⇒1000種類のうちの何番目と判定されたか、その番号です。

Predicted:の出力内容の意味は、 [('n04376876', 'syringe', 0.68175328)]
'n04376876'⇒WordNet ID,'syringe'⇒判定された分類の名前、0.68175328⇒判定の確信度です。
WordNetはプリンストン大学が始めた自然言語処理の同義語グループ分類辞書で、そのIDを意味しています。
