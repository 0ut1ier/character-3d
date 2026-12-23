<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/logo.svg" width="100" alt="character-3d">
</p>

<h1 align="center">character-3d</h1>

<p align="center">
  <strong>Guide an AI agent to build and refine editable Blender characters from artwork and organize a modeling guide you can search by part.</strong>
</p>

<p align="center">
  <a href="./README.md">中文</a> · <strong>English</strong> · <a href="./README.ja.md">日本語</a> | <a href="./SKILL.md">文档</a> | <a href="./CONTRIBUTING.md">贡献</a> | <a href="https://github.com/CheshireMew/character-3d/issues">反馈</a>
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

## Start with a character drawing

`character-3d` is an Agent Skill. Give a compatible AI agent your artwork to prepare a modeling guide or start a Blender character. If you already have a `.blend` file, tell the agent what looks off and what to preserve.

For instance, a bob can look heavy because the locks are too wide from the front or too thick in profile. This diagram shows how a guide curve sets the flow of one lock and how progressively smaller cross sections give it a lighter tip.

![A guide curve, tapered cross sections and the resulting split hair tip](assets/readme/hero.svg)

## Install and try it

Run this command with Node.js installed, then select your agent.

```sh
npx skills add CheshireMew/character-3d
```

Attach a drawing and try a focused request.

> Use $character-3d to prepare head references from this artwork. Show the front, profile and main hair groups. Mark any inferred contours hidden by hair. Let me review the views before editing the model.

Check which drawing the agent used for the front view. Compare the eye line, chin and hair roots across views. Inferred shapes should be identified. Creating new illustrations requires an agent with image generation tools.

## Choose a task

| What you have | What to ask for | What to review |
| --- | --- | --- |
| Artwork, turnarounds or a turntable video | Prepare an AI modeling guide | A PDF, an index searchable by part, figure or page, and editable layout files |
| Artwork and an optional base mesh | Build the character in Blender | An editable project, modeling scripts, clay renders and fully shaded previews from matching cameras |
| An existing project and a specific issue | Revise one part while preserving the baseline | A separate candidate file, a reference overlay and new renders of the affected views |

**Example revision**

> Use $character-3d to check the cheek width. Hide the side locks and ears, then measure from cheek to cheek at the same height. Keep the chin and expression. Show the revised clay head and the complete hairstyle from the same camera.

When a construction problem comes up, the agent looks for public tutorials, explains the relevant principle and tests it on one part. The final guide uses selected artwork and verified views of the current model. Pitfalls are described in text.

## Run the tools

Start with the [skill instructions](SKILL.md) to organize existing references. To work on a local model, the agent needs command execution. From the skill root, these commands show detected tools and list the available commands.

```sh
python -X utf8 -B scripts/run.py tools
python -X utf8 -B scripts/run.py capabilities
```

The launcher uses Python 3. Use Blender for modeling and rendering, and FFmpeg for frame extraction and overlays. The PDF template needs ReportLab, Pillow, pypdf and fonts that cover the selected language. Tools are discovered via `PATH` or a local, untracked `local.json`. The command examples primarily use Windows PowerShell.

The detailed guides are in Chinese.

- [Tool setup and commands](references/tools.md) · [Optional base meshes](references/bases.md)
- [Guide layout and indexing](references/model-guide.md) · [Reference alignment](references/alignment.md) · [Tutorials and verification](references/tutorials.md)

## License and assets

The skill, scripts and documentation are licensed under [MPL-2.0](LICENSE). Artwork, meshes, textures and generated projects stay local. The [base mesh manifest](references/bases.json) lists sources and import settings. Check the terms for each third-party asset before use.
