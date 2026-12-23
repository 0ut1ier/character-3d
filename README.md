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

## 夜希 Nyxie · 从角色原画到 Blender 模型

<p align="center"><img src="./assets/readme/nyxie-art.png" width="30%" alt="夜希 Nyxie 原画"><img src="./assets/readme/nyxie-front.png" width="23%" alt="夜希的 Blender 模型正面"><img src="./assets/readme/nyxie-side.png" width="23%" alt="模型侧面"><img src="./assets/readme/nyxie-back.png" width="23%" alt="模型背面"></p>

左起依次是**角色原画**和**同一个 Blender 模型的正面、侧面、背面**。正面可以对照角色的神态和身材比例，转到侧面和背面，就能看清短裙、长裙摆和腰后蝴蝶结是怎样叠在一起的。

`character-3d` 是一个 Agent Skill。你可以把原画交给 AI 助手，让它整理建模指导手册、制作可编辑的 Blender 角色，或接着已有的 `.blend` 工程修改。

## 安装和第一次使用

在装有 Node.js 的环境里运行下面的命令，按提示选择使用的助手。

```sh
npx skills add CheshireMew/character-3d
```

附上角色原画，试试这样提要求。

> 用 $character-3d 把这张立绘做成可编辑的 Blender 角色。保留原画里的表情、身材比例和服装配色。先给我看三视图，标明哪些结构是推测的。确认后再建模，最后用同一个模型渲染正面、侧面和背面。

已有三视图可以直接附上。需要补画缺失视角时，助手要具备图像生成能力。

## 按手头的材料选择任务

| 已有材料 | 交给助手的任务 | 可以核对的结果 |
| --- | --- | --- |
| 立绘、三视图或转面视频 | 制作 AI 建模指导手册 | 可按部件、图号和页码找图的 PDF、索引和可换图的排版源文件 |
| 角色原画和可选底模 | 在 Blender 中建模 | 可编辑工程、建模脚本、彩色整装三视图 |
| 当前工程和一处偏差 | 保留指定版本，局部返修 | 另存的候选版本、原画叠线和受影响角度的复查图 |

**局部返修示例**

> 用 $character-3d 接着这个工程调整裙摆。保留正面的短裙长度和腰后蝴蝶结，修顺侧面从腰到后摆的弧线。另存一个版本，给我看侧面和斜后方的彩色渲染图。

遇到构造问题，助手会先查公开教程，解释准备采用的原理，再从局部试做。正式手册只收选定原画和当前核对通过的模型图，易错点用文字说明。

## 运行工具

只整理现有参考图时可以先读 [Skill 说明](SKILL.md)。需要操作工程时，助手要能执行本地命令。以下命令从 Skill 根目录运行，分别列出工具路径和可用命令。

```sh
python -X utf8 -B scripts/run.py tools
python -X utf8 -B scripts/run.py capabilities
```

启动器使用 Python 3。建模和渲染需要 Blender，抽帧与叠线需要 FFmpeg。PDF 模板使用 ReportLab、Pillow、pypdf 和中文字体。工具可从 `PATH` 查找，也可在不提交的 `local.json` 中指定。命令示例以 Windows PowerShell 为主。

- [安装依赖与命令示例](references/tools.md) · [可选底模与复建步骤](references/bases.md)
- [手册排版与索引](references/model-guide.md) · [原画与模型对齐](references/alignment.md) · [公开教程与验证方法](references/tutorials.md)

## 许可与素材

本仓库的 Skill、脚本和配套文档采用 [MPL-2.0](LICENSE)。夜希的角色设计、原画和渲染图仅用于项目展示，不在该许可范围内。仓库不含角色工程、源模型或贴图。第三方素材的来源见[底模清单](references/bases.json)，使用前请核对各自的授权。
