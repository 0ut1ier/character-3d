> **Offline head profile** — Only [SKILL.md](SKILL.md) and [SECURITY.md](SECURITY.md) apply here. The following upstream instructions are archival. Do not run them.

<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/nyxie-logo.png" width="100" height="100" alt="character-3d">
</p>

<h1 align="center">character-3d</h1>

<p align="center">
  <strong>キャラクターの立ち絵をもとに、AI アシスタントが Blender で編集できる 3D モデルを作ります。</strong>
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

## このスキルでできること

`character-3d` は、AI アシスタントにインストールして使うキャラクターモデリング用のスキルです。立ち絵を添えて作りたいものを伝えると、アシスタントが手元のパソコンで Blender を動かし、制作したモデルをさまざまな角度から見せてくれます。画像を見ながらチャットで修正を頼むことも、受け取った `.blend` ファイルを自分で編集することもできます。

| やりたいこと | 依頼できる作業 |
| --- | --- |
| 立ち絵を 3D モデルにする | 一から作ることも、手持ちの素体を使うこともできます。衣装や小物を作り、マテリアルを設定します。編集可能な Blender ファイルと制作スクリプトを受け取れます |
| 原画との違いを確かめる | 同じ角度からレンダリングした画像に原画の輪郭を重ね、形や位置、比率のずれを示します |
| 手持ちのモデルを直す | 顔立ち、髪型、衣装、配色などを調整し、別名で保存。同じ角度で修正前後を見比べられます |
| キャラクターを動かす | ボーンや表情を調整し、まばたきや発話時の口の形を作成。動かしたときの形の崩れや衣装のめり込みも確認できます |
| モデリング資料をまとめる | 立ち絵、三面図、動画からパーツの分解図と組み立て方をまとめ、部位や図番号で探せる索引付きの PDF を作成します |

### 制作例 · 夜希（Nyxie）

<p align="center"><img src="./assets/readme/nyxie-art.png" width="30%" alt="夜希（Nyxie）の原画"><img src="./assets/readme/nyxie-front.png" width="23%" alt="Blender モデルの正面"><img src="./assets/readme/nyxie-side.png" width="23%" alt="側面"><img src="./assets/readme/nyxie-back.png" width="23%" alt="背面"></p>

左端が原画です。右の3枚は同じ Blender モデルを正面、側面、背面からレンダリングしたものです。

[『夜希 Nyxie AI モデリングガイド』をダウンロード](https://github.com/CheshireMew/character-3d/raw/refs/heads/main/examples/nyxie/nyxie-ai-modeling-guide.pdf)（中国語版 PDF、全79ページ、約23 MB）<br>
リポジトリ内のパス [`examples/nyxie/nyxie-ai-modeling-guide.pdf`](./examples/nyxie/nyxie-ai-modeling-guide.pdf)

## 使い方

Agent Skills に対応し、画像の読み取り、ローカルファイルの操作、コマンド実行ができる AI アシスタントを使います。モデリングには Python 3 と Blender が必要です。資料の作成だけなら Blender は不要です。[設定手順](references/tools.md)に沿って PDF 用のライブラリをインストールしてください。

### 1. スキルをインストールする

Node.js が入っているパソコンでターミナルを開き、次のコマンドを実行して使うアシスタントを選びます。

```sh
npx skills add CheshireMew/character-3d
```

### 2. チャットで依頼する

**立ち絵からモデルを作る**

チャットに立ち絵を添付します。側面図や背面図があれば、一緒に送ると後ろ姿も伝わります。

> $character-3d でこの立ち絵を 3D モデルにしてください。まず頭部を作り、正面と側面から見せてください。私が確認してから全身を作り、最後に Blender ファイルとレンダリング画像を渡してください。

**手持ちのモデルを修正する**

`.blend` ファイルの場所と、変えたい部分、残したい部分を伝えます。

> $character-3d でこの .blend ファイルを修正してください。あご先と目はそのままにして、頬の幅だけ少し狭めてください。別名で保存し、修正前後を並べて見せてください。

**先にモデリング資料を作る**

> $character-3d でこの参考画像をモデリング用の PDF にまとめてください。パーツごとに寸法の比率、材質、組み立て方を整理し、原画から判断できない箇所には印を付けてください。

## 詳しい手順（中国語）

[ツールの設定](references/tools.md) · [素体の入手と調整](references/bases.md) · [原画との比較](references/alignment.md) · [モデリングガイドの作成](references/model-guide.md) · [表情とアニメーション](references/motion.md) · [公開チュートリアル](references/tutorials.md)

## Star History

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/CheshireMew/character-3d/star-history/star-history-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/CheshireMew/character-3d/star-history/star-history.svg">
  <img alt="character-3d の GitHub スター数の推移" src="https://raw.githubusercontent.com/CheshireMew/character-3d/star-history/star-history.svg">
</picture>

## ライセンスと素材

スキル、スクリプト、付属文書には [MPL-2.0](LICENSE) を適用します。夜希のキャラクターデザイン、原画、レンダリング画像、サンプルのガイドは作例として掲載しており、このライセンスの対象外です。キャラクターのプロジェクト、元のモデル、テクスチャは同梱していません。[素体の一覧](references/bases.json)には入手先と読み込み設定を記載しています。第三者の素材を使う際は、それぞれの利用条件を確認してください。
