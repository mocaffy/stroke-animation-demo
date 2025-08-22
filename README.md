# 手書き風 SVG アニメーションのデモ

vivus.js を使って、手書き風のアニメーションを作成するデモです。

## 3_tracing のアセット作成手順

ImageMagick と Autotrace と Python をインストールしておきます。

```bash
cd 3_tracing

# source.png: 元となる画像ファイル
# 大きいのでリサイズ
magick assets/source.png -scale 50% assets/color.png

# モノクロの線画画像も作成
magick assets/color.png -colorspace Gray -threshold 34% assets/outline.png

# 線画画像の中心線を抽出してSVGファイルとして保存
autotrace assets/outline.png -output-format svg -output-file assets/autotrace_output.svg \
  --centerline \
  --color-count 2 \
  --despeckle-level 10 \
  --filter-iterations 1

# 各パーツを順番にアニメーションするため、
# 1 つにまとめられた path タグを複数に分割して stroke.svg として保存
python split_svg_paths.py assets/autotrace_output.svg assets/stroke.svg

# 線画の黒い部分を透明にしてマスク画像を作成
magick assets/outline.png -fuzz 20% -transparent black assets/mask.png
```

## ライセンスについて

このプロジェクトのソースコードは [MIT License](LICENSE) の下で公開されています。

本プロジェクトには、漢字の筆順データとして [KanjiVG](https://github.com/KanjiVG/kanjivg) を含んでいます。  
KanjiVG は Ulrich Apel 氏によって作成され、[Creative Commons Attribution-ShareAlike 3.0](https://creativecommons.org/licenses/by-sa/3.0/) の下で提供されています。
