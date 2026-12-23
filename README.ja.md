<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/logo.svg" width="100" alt="character-3d">
</p>

<h1 align="center">character-3d</h1>

<p align="center">
  <strong>キャラクターの原画をもとに、AI エージェントが編集可能な Blender モデルを制作・修正し、部位ごとに図を探せるモデリングガイドをまとめます。</strong>
</p>

<p align="center">
  <a href="./README.md">中文</a> · <a href="./README.en.md">English</a> · <strong>日本語</strong> | <a href="./SKILL.md">文档</a> | <a href="./CONTRIBUTING.md">贡献</a> | <a href="https://github.com/CheshireMew/character-3d/issues">反馈</a>
</p>

<p align="center">
  <a href="https://x.com/0xCheshire" title="X"><img src="https://img.shields.io/badge/X-%400xCheshire-000000?logo=x&amp;logoColor=white" alt="X：@0xCheshire"></a>
  <a href="https://t.me/CheshireBTC" title="Telegram"><img src="https://img.shields.io/badge/Telegram-CheshireBTC-26A5E4?logo=telegram&amp;logoColor=white" alt="Telegram：CheshireBTC"></a>
  <a href="https://blog.blacknico.com/" title="Blog"><img src="https://img.shields.io/badge/Blog-blog.blacknico.com-2E7D32?logo=rss&amp;logoColor=white" alt="博客：blog.blacknico.com"></a>
  <a href="https://blacknico.com/" title="Homepage"><img src="https://img.shields.io/badge/Home-blacknico.com-1F6FEB?logo=googlechrome&amp;logoColor=white" alt="个人主页：blacknico.com"></a>
</p>

<p align="center">
  <a href="https://github.com/CheshireMew/character-3d/stargazers"><img src="https://img.shields.io/github/stars/CheshireMew/character-3d?style=flat" alt="GitHub Stars"></a>
  <a href="https://github.com/CheshireMew/character-3d/forks"><img src="https://img.shields.io/github/forks/CheshireMew/character-3d?style=flat" alt="GitHub Forks"></a>
  <a href="https://github.com/CheshireMew/character-3d/blob/main/LICENSE"><img src="https://img.shields.io/github/license/CheshireMew/character-3d?style=flat" alt="Repository License"></a>
</p>

<!-- readme-header:end -->

## 夜希（Nyxie）· 原画から Blender モデルへ

<p align="center"><img src="./assets/readme/nyxie-art.png" width="30%" alt="夜希（Nyxie）の原画"><img src="./assets/readme/nyxie-front.png" width="23%" alt="Blender モデルの正面"><img src="./assets/readme/nyxie-side.png" width="23%" alt="側面"><img src="./assets/readme/nyxie-back.png" width="23%" alt="背面"></p>

左から、**キャラクター原画**、**同じ Blender モデルの正面・側面・背面**です。正面では表情や頭身を原画と見比べられます。横と後ろから見ると、短いスカートと長い裾、腰のリボンがどう重なっているかが分かります。

`character-3d` はキャラクター制作のための Agent Skill です。対応する AI エージェントに原画を渡すと、モデリングガイドの作成、編集可能な Blender モデルの制作、既存の `.blend` ファイルの修正を依頼できます。

## インストールと最初の依頼

Node.js を利用できる環境で次のコマンドを実行し、使うエージェントを選びます。

```sh
npx skills add CheshireMew/character-3d
```

原画を添付して、次のように依頼してみてください。

> $character-3d でこの立ち絵を編集可能な Blender モデルにしてください。原画の表情、頭身、衣装の配色を保ってください。まず三面図を見せて、推測した部分を明記してください。確認後にモデリングを進め、最後に同じモデルを正面・側面・背面からレンダリングしてください。

三面図があれば一緒に添付してください。足りない角度の絵を描き起こすには、画像生成に対応したエージェントが必要です。

## 手元の資料に合わせて依頼する

| 手元にあるもの | 依頼する作業 | 確認できる成果物 |
| --- | --- | --- |
| 立ち絵、三面図、ターンテーブル動画 | AI モデリングガイドの作成 | PDF、部位・図番号・ページで検索できる索引、図を差し替えられる組版用ファイル |
| 原画と必要に応じて素体 | Blender でのモデリング | 編集可能なプロジェクト、制作スクリプト、彩色モデルを三方向から見たレンダリング画像 |
| 既存のプロジェクトと修正箇所 | 元の版を残した部分修正 | 別名保存した修正版、原画の線を重ねた図、影響のある角度からの確認画像 |

**修正の依頼例**

> $character-3d でこのプロジェクトのスカートの裾を調整してください。前の丈と腰のリボンはそのままに、横から見たときに腰から後ろの裾までが自然な曲線になるようにしてください。別名で保存し、側面と斜め後ろからのカラー画像を見せてください。

構造に問題がある場合は、公開チュートリアルを調べ、応用する原理を説明してから一部分で試します。完成版のガイドには採用した原画と、現行モデルで確認済みの図だけを掲載し、注意点は文章で伝えます。

## ツールを使う

既存資料を整理する場合は[スキルの手順](SKILL.md)から始められます。ローカルのモデルを編集するにはコマンドを実行できる環境が必要です。スキルのルートで次のコマンドを実行すると、検出されたツールとコマンド一覧を確認できます。

```sh
python -X utf8 -B scripts/run.py tools
python -X utf8 -B scripts/run.py capabilities
```

起動には Python 3、モデリングとレンダリングには Blender、動画のフレーム抽出と線の重ね合わせには FFmpeg を使います。PDF テンプレートには ReportLab、Pillow、pypdf と使用言語に対応したフォントが必要です。ツールの場所は `PATH` または Git 管理外の `local.json` で指定できます。コマンド例は主に Windows PowerShell 向けです。

以下の詳しい手順は中国語で記載しています。

- [ツールの準備とコマンド例](references/tools.md) · [素体の入手と復元](references/bases.md)
- [ガイドの組版と索引](references/model-guide.md) · [原画とモデルの位置合わせ](references/alignment.md) · [チュートリアルと検証方法](references/tutorials.md)

## ライセンスと素材

スキル、スクリプト、付属文書には [MPL-2.0](LICENSE) を適用します。夜希のキャラクターデザイン、原画、レンダリング画像は作例として掲載しており、このライセンスの対象外です。キャラクターのプロジェクト、元のモデル、テクスチャは同梱していません。[素体の一覧](references/bases.json)には入手先と読み込み設定を記載しています。第三者の素材を使う際は、それぞれの利用条件を確認してください。
