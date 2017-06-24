# 画像分類をしてみよう

　本講座では、Keras フレームワークを用いて Tensorflow で一から画像分類する学習モデルを配布しています。

　Raspberry Pi に SSH ログインすると、以下手順で学習と結果のテストを実行できます。

```
cd ~/keras-ppap
python train.py            ## data/trainフォルダにある画像の学習が始まります。
python test.py sample.jpg  ## 指定した画像ファイルを解析して分類を回答します。
```

画像データのフォルダ配置は以下の様に学習用に２４ファイル学習した結果の確認用に６ファイルを使用します。本サンプルは３つのクラスの分類ですが、クラスを増やせば多くのクラスの分類が可能となります。


```
data/
    train/
        apple/
            apple001.jpg
            apple002.jpg
            ...
        pineapple/
            pineapple001.jpg
            pineapple002.jpg
            ...
        pen/
            pen001.jpg
            pen002.jpg
            ...
    validation/
        apple/
            apple025.jpg
            apple026.jpg
            ...
        pineapple/
            pineapple025.jpg
            pineapple026.jpg
            ...
        pen/
            pen025.jpg
            pen026.jpg
            ...
``` 
