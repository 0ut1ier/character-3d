<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/logo.svg" width="100" alt="character-3d">
</p>

<h1 align="center">character-3d</h1>

<p align="center">
  <strong>让 AI 助手对照角色原画制作和修正可编辑的 Blender 模型，并整理可按部件查图的建模指导手册。</strong>
</p>

<p align="center">
  <strong>中文</strong> · <a href="./README.en.md">English</a> · <a href="./README.ja.md">日本語</a> | <a href="./SKILL.md">文档</a> | <a href="./CONTRIBUTING.md">贡献</a> | <a href="https://github.com/CheshireMew/character-3d/issues">反馈</a>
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

## 从一张原画开始

`character-3d` 是一个 Agent Skill。把原画交给支持 Skill 的 AI 助手，可以先整理造型依据，也可以直接制作角色。已有 `.blend` 工程时，告诉它要改哪里、哪些地方必须保留。

例如，短发看着很厚，问题可能出在发束宽度，也可能出在侧面的厚度。下面用一束头发示意怎样沿原画描出走势，再用截面控制体积，让发尾逐渐收薄。

![同一束头发的引导曲线、沿线渐缩的截面和分叉发梢示意](assets/readme/hero.svg)

## 安装和第一次使用

在装有 Node.js 的环境里运行下面的命令，按提示选择使用的助手。

```sh
npx skills add CheshireMew/character-3d
```

附上原画，试着给出一个范围明确的请求。

> 用 $character-3d 对照这张原画整理头部建模依据。先给出正面、侧面和发束分区，标出被头发挡住、只能推测的位置。先看图，暂时不改模型。

先看助手采用了哪张正面图，再核对不同视角里眼线、下巴和发根的位置。原画没有画出的结构应当单独标明。补画视图需要助手具备图像生成能力。

## 按手头的材料选择任务

| 已有材料 | 交给助手的任务 | 可以核对的结果 |
| --- | --- | --- |
| 立绘、三视图或转面视频 | 制作 AI 建模指导手册 | 可按部件、图号和页码找图的 PDF、索引和可换图的排版源文件 |
| 角色原画和可选底模 | 在 Blender 中建模 | 可编辑工程、建模脚本、同机位白模与彩色整装预览 |
| 当前工程和一处偏差 | 保留指定版本，局部返修 | 另存的候选版本、原画叠线和受影响角度的复查图 |

**返修示例**

> 用 $character-3d 检查这个角色的脸颊。先隐藏侧发和人耳，量同一高度左右脸颊之间的距离。保留下巴和眼神，改完用相同机位给我看裸头白模和带发效果。

遇到构造问题，助手会先查公开教程，解释准备采用的原理，再从局部试做。正式手册只收选定原画和当前核对通过的模型图，易错点用文字说明。

## 运行工具

只整理现有参考图时可以先读 [Skill 说明](SKILL.md)。需要操作工程时，助手要能执行本地命令。以下命令从 Skill 根目录运行，分别列出工具路径和可用命令。

```sh
python -X utf8 -B scripts/run.py tools
python -X utf8 -B scripts/run.py capabilities
```

启动器使用 Python 3。建模和渲染需要 Blender，抽帧与叠线需要 FFmpeg。PDF 模板使用 ReportLab、Pillow、pypdf 和中文字体。工具可从 `PATH` 查找，也可在不提交的 `local.json` 中指定。命令示例以 Windows PowerShell 为主。

- [安装依赖与命令示例](references/tools.md) · [可选底模与复建步骤](references/bases.md)
- [手册排版与索引](references/model-guide.md) · [原画与白模对齐](references/alignment.md) · [公开教程与验证方法](references/tutorials.md)

## 许可与素材

本仓库的 Skill、脚本和配套文档采用 [MPL-2.0](LICENSE)。原画、模型、贴图与生成工程由使用者自行保管。仓库只提供[底模来源和导入清单](references/bases.json)，使用第三方素材时请核对各自的授权。
